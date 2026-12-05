"""Offline tests for scripts/profile_status.py (stdlib unittest, no network)."""

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "profile_status.py"
spec = importlib.util.spec_from_file_location("profile_status", SCRIPT)
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)


def row(**kw):
    base = {"name": "demo", "role": "Demo app", "branch": "main", "status": "Deployed",
            "upstream": "up/demo", "based_on": "1.2.3", "latest": "1.2.3",
            "latest_url": "https://github.com/up/demo/releases/tag/1.2.3",
            "build": "1.2.3-lab.4", "build_url": "https://github.com/x/runs/1",
            "build_date": "2026-12-01", "open_prs": 2}
    base.update(kw)
    return base


DOC = "# Title\n\nintro\n\n<!-- status:start -->\nold\n<!-- status:end -->\n\ntail\n"


class Freshness(unittest.TestCase):
    def test_current_behind_ahead(self):
        self.assertEqual(ps.freshness("1.3.25", "1.3.25"), "current")
        self.assertEqual(ps.freshness("1.3.25", "1.3.27"), "behind")
        self.assertEqual(ps.freshness("v2026.10.1", "v2026.12.0"), "behind")
        self.assertEqual(ps.freshness("v3.10.0", "v3.9.9"), "ahead")  # numeric, not text order

    def test_bad_version_raises(self):
        with self.assertRaises(ValueError):
            ps.freshness("main", "1.0.0")


class RenderBody(unittest.TestCase):
    def test_table_shape(self):
        body = ps.render_body([row(), row(name=".github", upstream=None, based_on=None,
                                          latest=None, latest_url=None, build=None,
                                          build_url=None, build_date=None, open_prs=0)])
        lines = body.splitlines()
        self.assertEqual(len(lines), 4)
        cols = lines[0].count("|")
        self.assertTrue(all(l.count("|") == cols for l in lines), body)
        self.assertIn("(current)", lines[2])
        self.assertIn("[1.2.3-lab.4](https://github.com/x/runs/1)", lines[2])
        self.assertIn("[2](https://github.com/cavnfox-lab/demo/pulls)", lines[2])
        self.assertIn("| — | — | — | — | — |", lines[3])

    def test_behind_and_missing_build(self):
        body = ps.render_body([row(latest="1.3.0", build=None, build_url=None, build_date=None)])
        self.assertIn("(behind)", body)
        self.assertIn("none yet", body)

    def test_deterministic(self):
        rows = [row(), row(name="other")]
        self.assertEqual(ps.render_body(rows), ps.render_body([dict(r) for r in rows]))


class Collect(unittest.TestCase):
    def test_archived_and_private_repos_are_skipped(self):
        repos = [{"name": "holyarrs", "default_branch": "homelab"},
                 {"name": "old", "default_branch": "main", "archived": True},
                 {"name": "hidden", "default_branch": "main", "private": True},
                 {"name": "newthing", "default_branch": "main", "archived": False}]
        self.assertEqual(sorted(ps.active_public(repos)), ["holyarrs", "newthing"])

    def test_unknown_public_repo_and_no_archived_row(self):
        repos = [{"name": "holyarrs", "default_branch": "homelab"},
                 {"name": ".github", "default_branch": "main"},
                 {"name": "old", "default_branch": "main", "archived": True},
                 {"name": "newthing", "default_branch": "main"}]
        cfg_rows = {c["name"]: row(name=c["name"]) for c in ps.REPOS}
        with mock.patch.object(ps, "gh_api", side_effect=[repos, []]), \
             mock.patch.object(ps, "collect_repo", side_effect=lambda c: cfg_rows[c["name"]]):
            rows = ps.collect()
        names = [r["name"] for r in rows]
        self.assertEqual(names, ["holyarrs", ".github", "newthing"])
        self.assertEqual(rows[-1]["role"], "Not described yet")
        self.assertNotIn("old", ps.render_body(rows))

    def test_config_lists_active_repos_only(self):
        self.assertEqual([c["name"] for c in ps.REPOS], ["holyarrs", ".github"])
        ci = [c for c in ps.REPOS if c["name"] == ".github"][0]
        self.assertEqual(ci["workflow"], "test.yml")


class UpdatedText(unittest.TestCase):
    def test_replaces_only_between_markers(self):
        new = ps.updated_text(DOC, ps.render_body([row()]), "2026-12-05")
        self.assertTrue(new.startswith("# Title\n\nintro\n\n<!-- status:start -->\n| Repository"))
        self.assertTrue(new.endswith("<!-- status:end -->\n\ntail\n"))
        self.assertIn("Updated 2026-12-05 UTC by the [profile workflow]", new)

    def test_idempotent_when_only_date_differs(self):
        body = ps.render_body([row()])
        first = ps.updated_text(DOC, body, "2026-12-05")
        self.assertIsNone(ps.updated_text(first, body, "2026-12-06"))
        changed = ps.render_body([row(open_prs=3)])
        self.assertIsNotNone(ps.updated_text(first, changed, "2026-12-06"))

    def test_markers_required(self):
        with self.assertRaises(ValueError):
            ps.updated_text("no markers here\n", "x", "2026-12-05")
        with self.assertRaises(ValueError):
            ps.split(DOC + DOC)


class Main(unittest.TestCase):
    def _readme(self, text=DOC):
        tmp = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False)
        tmp.write(text)
        tmp.close()
        self.addCleanup(Path(tmp.name).unlink)
        return Path(tmp.name)

    def test_failed_lookup_leaves_file_untouched(self):
        path = self._readme()
        with mock.patch.object(ps, "collect", side_effect=ps.LookupFailed("boom")):
            self.assertEqual(ps.main(["--readme", str(path)]), 1)
        self.assertEqual(path.read_text(), DOC)

    def test_gh_error_becomes_lookup_failed(self):
        failed = mock.Mock(returncode=1, stdout="", stderr="HTTP 404: Not Found")
        with mock.patch.object(ps.subprocess, "run", return_value=failed):
            with self.assertRaises(ps.LookupFailed):
                ps.gh_api("repos/x/y")

    def test_missing_markers_exit_2(self):
        path = self._readme("nothing\n")
        self.assertEqual(ps.main(["--readme", str(path)]), 2)
        self.assertEqual(path.read_text(), "nothing\n")

    def test_check_does_not_write(self):
        path = self._readme()
        with mock.patch.object(ps, "collect", return_value=[row()]):
            self.assertEqual(ps.main(["--check", "--readme", str(path)]), 0)
        self.assertEqual(path.read_text(), DOC)

    def test_write_then_unchanged(self):
        path = self._readme()
        with mock.patch.object(ps, "collect", return_value=[row()]):
            self.assertEqual(ps.main(["--readme", str(path)]), 0)
            once = path.read_text()
            self.assertNotEqual(once, DOC)
            self.assertEqual(ps.main(["--readme", str(path)]), 0)
        self.assertEqual(path.read_text(), once)


if __name__ == "__main__":
    unittest.main()
