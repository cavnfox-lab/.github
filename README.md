# .github

Organization-wide files for `cavnfox-lab`: the public profile and default
community files.

| Path | What it is |
|---|---|
| `profile/README.md` | The organization profile shown on the org page; its status table is generated |
| `profile/banner-light.svg`, `profile/banner-dark.svg` | Profile header for light and dark themes |
| `scripts/profile_status.py` | Rewrites the status table in the profile from public repo data (`--check` prints it without writing) |
| `.github/workflows/profile-status.yml` | Runs that script daily, on demand and on profile changes; commits only when the table changed |
| `.github/workflows/test.yml` | Runs the unit tests on pull requests and on `main` |
| `test/` | The unit tests (offline, standard library only) |
| `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` | Defaults for org repos that have none of their own |

Run the tests locally:

```
python3 -m unittest discover -s test -p "test_*.py" -v
```
