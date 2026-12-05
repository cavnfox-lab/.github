# .github

Organization-wide files for `cavnfox-lab`: the public profile, shared CI for
the forks, and default community files.

| Path | What it is |
|---|---|
| `profile/README.md` | The organization profile shown on the org page; its status table is generated |
| `profile/banner-light.svg`, `profile/banner-dark.svg` | Profile header for light and dark themes |
| `scripts/profile_status.py` | Rewrites the status table in the profile from public repo data (`--check` prints it without writing) |
| `.github/workflows/profile-status.yml` | Runs that script daily, on demand and on profile changes; commits only when the table changed |
| `.github/workflows/build-test.yml` | Reusable workflow: build the fork's image, smoke test it, optional compose test |
| `.github/workflows/sync-upstream.yml` | Reusable workflow: merge the latest stable upstream release into a fork and open a PR |
| `.github/workflows/test-sync-upstream.yml` | Offline tests for `sync-upstream.yml` and `scripts/profile_status.py` (runs here on PRs and on `main`) |
| `test/` | The tests those runs use |
| `docs/sync-upstream.md` | How the shared sync works and how to test it |
| `workflow-templates/` | Starter workflows offered to org repos in the Actions tab |
| `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` | Defaults for org repos that have none of their own |

## Who calls what

| Fork | Calls `build-test.yml` | Calls `sync-upstream.yml` | Release workflow |
|---|---|---|---|
| wizarr | yes (`fork-build-test.yml`) | yes (`fork-sync-upstream.yml`, daily) | `fork-auto-release.yml` then `fork-release.yml` |
| seerr | yes (`fork-build-test.yml`) | yes (`fork-sync-upstream.yml`, daily) | `fork-auto-release.yml` then `fork-release.yml` |
| holyarrs | no | no | `fork-image.yml` on branch `homelab` (self-contained) |

Forks call these workflows pinned to a full commit SHA, never a branch. After a
change here is merged, bump the pin in each fork in a reviewed PR.
