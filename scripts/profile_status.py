#!/usr/bin/env python3
"""Regenerate the status table in profile/README.md.

Only the text between <!-- status:start --> and <!-- status:end --> changes.
All data comes from public repository data through the gh CLI, so it runs
locally with your own login and in Actions with GH_TOKEN set to the
workflow's token. Python standard library only.

  python3 scripts/profile_status.py           # update the file if the table changed
  python3 scripts/profile_status.py --check   # print the section, write nothing

Exit codes: 0 ok (changed or unchanged), 1 a lookup failed (file untouched),
2 the README has no markers.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ORG = "cavnfox-lab"
README = Path(__file__).resolve().parent.parent / "profile" / "README.md"
START = "<!-- status:start -->"
END = "<!-- status:end -->"
UPDATED_PREFIX = "Updated "
WORKFLOW_URL = f"https://github.com/{ORG}/.github/actions/workflows/profile-status.yml"
NONE = "—"
CAV_TAG = re.compile(r"^v\d+\.\d+\.\d+-cav\.[1-9]\d*$")

# What cannot be read from the API is stated here by hand: the role, and
# whether the private homelab runs the image (the deployment is private).
# kind "lab": image built by fork-image.yml on each push to the branch,
#             tagged <VERSION>-lab.<run number>.
# kind "cav": image built by fork-release.yml from a v<upstream>-cav.N tag.
# kind "ci":  no image; shows the latest test run on the branch.
REPOS = [
    {"name": "holyarrs", "role": "Library manager, requests and invites", "branch": "homelab",
     "upstream": "HolyArrs/HolyArrs", "kind": "lab", "workflow": "fork-image.yml",
     "status": "Deployed"},
    {"name": "wizarr", "role": "Earlier invite system", "branch": "main",
     "upstream": "wizarrrr/wizarr", "kind": "cav", "workflow": "fork-release.yml",
     "status": "Kept for rollback"},
    {"name": "seerr", "role": "Earlier request site", "branch": "develop",
     "upstream": "seerr-team/seerr", "kind": "cav", "workflow": "fork-release.yml",
     "status": "Kept for rollback"},
    {"name": ".github", "role": "This profile and shared CI", "branch": "main",
     "upstream": None, "kind": "ci", "workflow": "test-sync-upstream.yml",
     "status": "Shared CI"},
]


class LookupFailed(Exception):
    """A GitHub lookup failed; nothing is written."""


def gh_api(path: str, paginate: bool = False):
    cmd = ["gh", "api", "-H", "Accept: application/vnd.github+json", path]
    if paginate:
        cmd[2:2] = ["--paginate", "--slurp"]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise LookupFailed(f"gh api {path}: {exc}") from exc
    if out.returncode != 0:
        msg = (out.stderr or out.stdout).strip().splitlines()
        raise LookupFailed(f"gh api {path}: {msg[-1] if msg else 'exit ' + str(out.returncode)}")
    try:
        data = json.loads(out.stdout)
    except json.JSONDecodeError as exc:
        raise LookupFailed(f"gh api {path}: not JSON ({exc})") from exc
    if paginate:  # --slurp gives a list of pages
        data = [item for page in data for item in page]
    return data


def version_key(tag: str) -> tuple[int, ...]:
    m = re.match(r"^v?(\d+(?:\.\d+)*)", tag or "")
    if not m:
        raise ValueError(f"not a version: {tag!r}")
    return tuple(int(p) for p in m.group(1).split("."))


def freshness(based_on: str, latest: str) -> str:
    """'current', 'behind' or 'ahead' of the latest upstream stable release."""
    a, b = version_key(based_on), version_key(latest)
    return "current" if a == b else ("behind" if a < b else "ahead")


def file_text(repo: str, path: str, ref: str) -> str:
    data = gh_api(f"repos/{ORG}/{repo}/contents/{path}?ref={ref}")
    if not isinstance(data, dict) or data.get("encoding") != "base64":
        raise LookupFailed(f"{repo}:{path}@{ref}: unexpected contents response")
    return base64.b64decode(data["content"]).decode().strip()


def lab_version(repo: str, ref: str) -> str:
    text = file_text(repo, "VERSION", ref)
    if not re.fullmatch(r"\d+\.\d+\.\d+", text):
        raise LookupFailed(f"{repo}: VERSION at {ref[:12]} is not X.Y.Z: {text!r}")
    return text


def collect_repo(cfg: dict) -> dict:
    name, branch = cfg["name"], cfg["branch"]
    row = {"name": name, "role": cfg["role"], "branch": branch, "status": cfg["status"],
           "upstream": cfg.get("upstream"), "based_on": None, "latest": None,
           "latest_url": None, "build": None, "build_url": None, "build_date": None}

    pulls = gh_api(f"repos/{ORG}/{name}/pulls?state=open&per_page=100", paginate=True)
    row["open_prs"] = len(pulls)

    wf = cfg["workflow"]
    if cfg["kind"] == "lab":
        row["based_on"] = lab_version(name, branch)
        runs = gh_api(f"repos/{ORG}/{name}/actions/workflows/{wf}/runs"
                      f"?branch={branch}&status=success&per_page=1")["workflow_runs"]
        if runs:
            run = runs[0]
            row["build"] = f"{lab_version(name, run['head_sha'])}-lab.{run['run_number']}"
            row["build_url"], row["build_date"] = run["html_url"], run["created_at"][:10]
    elif cfg["kind"] == "cav":
        tags = [t["name"] for t in gh_api(f"repos/{ORG}/{name}/tags?per_page=100", paginate=True)]
        cav = sorted((t for t in tags if CAV_TAG.match(t)),
                     key=lambda t: (version_key(t), int(t.rsplit(".", 1)[1])))
        if not cav:
            raise LookupFailed(f"{name}: no v<version>-cav.N tag found")
        row["based_on"] = cav[-1].split("-cav.")[0]
        runs = gh_api(f"repos/{ORG}/{name}/actions/workflows/{wf}/runs"
                      f"?status=success&per_page=30")["workflow_runs"]
        for run in runs:  # newest first; only builds of a -cav.N tag count
            if CAV_TAG.match(run.get("head_branch") or ""):
                row["build"] = run["head_branch"]
                row["build_url"], row["build_date"] = run["html_url"], run["created_at"][:10]
                break
    elif cfg["kind"] == "ci":
        runs = gh_api(f"repos/{ORG}/{name}/actions/workflows/{wf}/runs"
                      f"?branch={branch}&status=completed&per_page=1")["workflow_runs"]
        if runs:
            run = runs[0]
            row["build"] = f"tests {'passed' if run['conclusion'] == 'success' else run['conclusion']}"
            row["build_url"], row["build_date"] = run["html_url"], run["created_at"][:10]

    if row["upstream"]:
        rel = gh_api(f"repos/{row['upstream']}/releases/latest")
        row["latest"], row["latest_url"] = rel["tag_name"], rel["html_url"]
    return row


def collect_extra(info: dict) -> dict:
    """A public repository not described in REPOS yet: show what the API knows."""
    pulls = gh_api(f"repos/{ORG}/{info['name']}/pulls?state=open&per_page=100", paginate=True)
    return {"name": info["name"], "role": "Not described yet", "branch": info["default_branch"],
            "status": NONE, "upstream": None, "based_on": None, "latest": None,
            "latest_url": None, "build": None, "build_url": None, "build_date": None,
            "open_prs": len(pulls)}


def collect() -> list[dict]:
    repos = gh_api(f"orgs/{ORG}/repos?type=public&per_page=100", paginate=True)
    public = {r["name"]: r for r in repos if not r.get("archived") and not r.get("private")}
    rows = []
    for cfg in REPOS:
        if cfg["name"] not in public:
            raise LookupFailed(f"{ORG}/{cfg['name']} is not a public, unarchived repository")
        rows.append(collect_repo(cfg))
    known = {c["name"] for c in REPOS}
    rows += [collect_extra(public[n]) for n in sorted(public) if n not in known]
    return rows


def link(text: str, url: str | None) -> str:
    return f"[{text}]({url})" if url else text


def render_body(rows: list[dict]) -> str:
    """The table, without the Updated line. Pure function of rows."""
    out = ["| Repository | Role | Branch | Upstream | Based on | Upstream stable | Latest build | Built | Open PRs | Status |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        repo_url = f"https://github.com/{ORG}/{r['name']}"
        upstream = link(r["upstream"], f"https://github.com/{r['upstream']}") if r["upstream"] else NONE
        if r["latest"] and r["based_on"]:
            latest = f"{link(r['latest'], r['latest_url'])} ({freshness(r['based_on'], r['latest'])})"
        else:
            latest = link(r["latest"], r["latest_url"]) if r["latest"] else NONE
        build = link(r["build"], r["build_url"]) if r["build"] else ("none yet" if r["upstream"] else NONE)
        out.append("| " + " | ".join([
            link(r["name"], repo_url), r["role"], f"`{r['branch']}`", upstream,
            r["based_on"] or NONE, latest, build, r["build_date"] or NONE,
            link(str(r["open_prs"]), f"{repo_url}/pulls"), r["status"],
        ]) + " |")
    return "\n".join(out)


def render_section(body: str, today: str) -> str:
    return f"{START}\n{body}\n\n{UPDATED_PREFIX}{today} UTC by the [profile workflow]({WORKFLOW_URL}).\n{END}"


def current_body(text: str) -> str:
    """The table now in the file, without the Updated line."""
    inner = split(text)[1]
    lines = [l for l in inner.strip("\n").splitlines() if not l.startswith(UPDATED_PREFIX)]
    return "\n".join(lines).strip("\n")


def split(text: str) -> tuple[str, str, str]:
    i, j = text.find(START), text.find(END)
    if i < 0 or j < 0 or j < i or text.count(START) != 1 or text.count(END) != 1:
        raise ValueError(f"expected exactly one {START} ... {END} pair")
    return text[:i], text[i + len(START):j], text[j + len(END):]


def updated_text(text: str, body: str, today: str) -> str | None:
    """New README text, or None when only the date would change."""
    if current_body(text) == body.strip("\n"):
        return None
    before, _, after = split(text)
    return before + render_section(body, today) + after


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="print the section, write nothing")
    ap.add_argument("--readme", type=Path, default=README)
    args = ap.parse_args(argv)
    text = args.readme.read_text()
    try:
        split(text)
    except ValueError as exc:
        print(f"error: {args.readme}: {exc}", file=sys.stderr)
        return 2
    try:
        rows = collect()
        body = render_body(rows)
    except (LookupFailed, KeyError, TypeError, ValueError) as exc:
        print(f"error: lookup failed, {args.readme} left untouched: {exc}", file=sys.stderr)
        return 1
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    if args.check:
        print(render_section(body, today))
        return 0
    new = updated_text(text, body, today)
    if new is None:
        print("status table unchanged; file not written")
        return 0
    args.readme.write_text(new)
    print(f"status table updated in {args.readme}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
