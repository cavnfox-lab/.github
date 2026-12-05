# cavnfox-lab

The repositories behind a private, agent-operated homelab. The homelab itself
lives in a private repository. What you can see here are the forks of the
open-source apps it runs, plus the shared CI those forks use.

## Repositories

| Repository | What it is | Status |
|---|---|---|
| [holyarrs](https://github.com/cavnfox-lab/holyarrs) | Fork of [HolyArrs](https://github.com/HolyArrs/HolyArrs), the library manager and request site | Active, deployed |
| [wizarr](https://github.com/cavnfox-lab/wizarr) | Fork of [Wizarr](https://github.com/wizarrrr/wizarr), the invite system for the media server | Active, deployed |
| [seerr](https://github.com/cavnfox-lab/seerr) | Fork of [Seerr](https://github.com/seerr-team/seerr), the earlier request site | Not deployed; kept for rollback |
| [.github](https://github.com/cavnfox-lab/.github) | This profile and shared CI workflows used by the wizarr and seerr forks | Active |

## How the pieces fit

- **The homelab runs the services.** It pulls the images built here, pinned to
  an exact version and digest. Nothing in these public repositories deploys
  anything by itself.
- **Each fork is upstream plus a small patch set.** Fixes we need go on top of
  the latest stable upstream release. Upstream releases are merged in, never
  rebased, so the fork keeps upstream's history.
- **Each fork builds its own image** on GitHub-hosted runners and publishes it
  to the GitHub Container Registry under this organization.

## How fork builds are named

| Fork | Built from | Image tag | Example |
|---|---|---|---|
| holyarrs | every push to branch `homelab` | `<upstream version>-lab.<N>` | `1.3.25-lab.16` |
| wizarr | an approved release dispatch on `main` | `v<upstream version>-cav.<N>` | `v2026.10.1-cav.1` |
| seerr | an approved release dispatch on `develop` | `v<upstream version>-cav.<N>` | `v3.5.1-cav.1` |

The part before the suffix is always the upstream release the build is based
on. The `-lab.N` and `-cav.N` suffixes mark our builds.

## Issues and contributions

A problem in the app itself belongs with the upstream project linked above.
A problem that only shows up in one of our builds belongs in that fork's
repository.
