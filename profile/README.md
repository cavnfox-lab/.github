<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cavnfox-lab/.github/main/profile/banner-dark.svg">
    <img src="https://raw.githubusercontent.com/cavnfox-lab/.github/main/profile/banner-light.svg" alt="cavnfox-lab: upstream apps plus a small patch set, built in the open" width="100%">
  </picture>
</p>

Welcome. These are the public repositories behind a private homelab. Each
fork here is an open-source app, kept on its latest stable release, plus a few
fixes of our own. We build our own images from them. The homelab itself is
private; nothing here deploys anything by itself.

- Found a bug in the app itself? Report it to the upstream project linked below.
- Found a bug that only shows up in our build? Open an issue in that fork.
- Want to help? Read [CONTRIBUTING.md](https://github.com/cavnfox-lab/.github/blob/main/CONTRIBUTING.md).

## Repositories

| Repository | What it is | Live |
|---|---|---|
| [holyarrs](https://github.com/cavnfox-lab/holyarrs) | Fork of [HolyArrs](https://github.com/HolyArrs/HolyArrs), the library manager, request site and invites. Work happens on branch `homelab`. | [![image build](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/holyarrs/fork-image.yml?branch=homelab&label=image%20build)](https://github.com/cavnfox-lab/holyarrs/actions/workflows/fork-image.yml?query=branch%3Ahomelab) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/holyarrs/homelab?label=last%20commit)](https://github.com/cavnfox-lab/holyarrs/commits/homelab) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/holyarrs?label=open%20PRs)](https://github.com/cavnfox-lab/holyarrs/pulls) |
| [wizarr](https://github.com/cavnfox-lab/wizarr) | Fork of [Wizarr](https://github.com/wizarrrr/wizarr), the earlier invite system. Not deployed; kept for rollback. | [![build test](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/wizarr/fork-build-test.yml?branch=main&label=build%20test)](https://github.com/cavnfox-lab/wizarr/actions/workflows/fork-build-test.yml) [![upstream sync](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/wizarr/fork-sync-upstream.yml?branch=main&label=upstream%20sync)](https://github.com/cavnfox-lab/wizarr/actions/workflows/fork-sync-upstream.yml) [![latest build](https://img.shields.io/github/v/tag/cavnfox-lab/wizarr?filter=*-cav.*&label=latest%20build)](https://github.com/cavnfox-lab/wizarr/tags) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/wizarr/main?label=last%20commit)](https://github.com/cavnfox-lab/wizarr/commits/main) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/wizarr?label=open%20PRs)](https://github.com/cavnfox-lab/wizarr/pulls) [![open issues](https://img.shields.io/github/issues/cavnfox-lab/wizarr?label=open%20issues)](https://github.com/cavnfox-lab/wizarr/issues) |
| [seerr](https://github.com/cavnfox-lab/seerr) | Fork of [Seerr](https://github.com/seerr-team/seerr), the earlier request site. Not deployed; kept for rollback. | [![build test](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/seerr/fork-build-test.yml?branch=develop&label=build%20test)](https://github.com/cavnfox-lab/seerr/actions/workflows/fork-build-test.yml) [![latest build](https://img.shields.io/github/v/tag/cavnfox-lab/seerr?filter=*-cav.*&label=latest%20build)](https://github.com/cavnfox-lab/seerr/tags) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/seerr/develop?label=last%20commit)](https://github.com/cavnfox-lab/seerr/commits/develop) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/seerr?label=open%20PRs)](https://github.com/cavnfox-lab/seerr/pulls) [![open issues](https://img.shields.io/github/issues/cavnfox-lab/seerr?label=open%20issues)](https://github.com/cavnfox-lab/seerr/issues) |
| [.github](https://github.com/cavnfox-lab/.github) | This profile and the shared CI the wizarr and seerr forks call. | [![sync tests](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/.github/test-sync-upstream.yml?branch=main&label=sync%20tests)](https://github.com/cavnfox-lab/.github/actions/workflows/test-sync-upstream.yml) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/.github/main?label=last%20commit)](https://github.com/cavnfox-lab/.github/commits/main) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/.github?label=open%20PRs)](https://github.com/cavnfox-lab/.github/pulls) |

## Status

The badges above are drawn live on every page view. The table below is
rewritten once a day by a workflow in this repository. It compares each fork
with the latest stable release of its upstream project.

<!-- status:start -->
| Repository | Role | Branch | Upstream | Based on | Upstream stable | Latest build | Built | Open PRs | Status |
|---|---|---|---|---|---|---|---|---|---|
| [holyarrs](https://github.com/cavnfox-lab/holyarrs) | Library manager, requests and invites | `homelab` | [HolyArrs/HolyArrs](https://github.com/HolyArrs/HolyArrs) | 1.3.25 | [1.3.27](https://github.com/HolyArrs/HolyArrs/releases/tag/1.3.27) (behind) | [1.3.25-lab.16](https://github.com/cavnfox-lab/holyarrs/actions/runs/47466140690) | 2026-12-05 | [0](https://github.com/cavnfox-lab/holyarrs/pulls) | Deployed |
| [wizarr](https://github.com/cavnfox-lab/wizarr) | Earlier invite system | `main` | [wizarrrr/wizarr](https://github.com/wizarrrr/wizarr) | v2026.10.1 | [v2026.12.0](https://github.com/wizarrrr/wizarr/releases/tag/v2026.12.0) (behind) | [v2026.10.1-cav.1](https://github.com/cavnfox-lab/wizarr/actions/runs/42956151518) | 2026-11-11 | [1](https://github.com/cavnfox-lab/wizarr/pulls) | Kept for rollback |
| [seerr](https://github.com/cavnfox-lab/seerr) | Earlier request site | `develop` | [seerr-team/seerr](https://github.com/seerr-team/seerr) | v3.5.1 | [v3.5.2](https://github.com/seerr-team/seerr/releases/tag/v3.5.2) (behind) | [v3.5.1-cav.1](https://github.com/cavnfox-lab/seerr/actions/runs/42956142880) | 2026-11-11 | [0](https://github.com/cavnfox-lab/seerr/pulls) | Kept for rollback |
| [.github](https://github.com/cavnfox-lab/.github) | This profile and shared CI | `main` | — | — | — | [tests passed](https://github.com/cavnfox-lab/.github/actions/runs/47486312670) | 2026-12-05 | [0](https://github.com/cavnfox-lab/.github/pulls) | Shared CI |

Updated 2026-12-05 UTC by the [profile workflow](https://github.com/cavnfox-lab/.github/actions/workflows/profile-status.yml).
<!-- status:end -->

## How changes flow

1. **Branch.** Fork the repository and branch from its working branch
   (`homelab` in holyarrs, `main` in wizarr, `develop` in seerr).
2. **Pull request.** Open a pull request back to that working branch. Keep it
   to one fix or feature.
3. **Checks.** In wizarr and seerr, CI runs on the pull request. Pull
   requests from outside contributors wait for approval before workflows run.
   holyarrs has no pull request check yet.
4. **The owner merges.** Org members open pull requests; only the owner's
   account merges.
5. **Image build.** holyarrs builds a new image on every merge to `homelab`.
   wizarr and seerr build one when a release tag is cut.
6. **The homelab picks it up.** The private homelab pins each image by its
   digest. A new build runs there only after that pin is moved to it.

Upstream releases are merged in, never rebased, so each fork keeps upstream's
history. In wizarr, a daily job opens a pull request when upstream ships a
new stable release.

## How builds are named

| Fork | Built from | Image tag | Example |
|---|---|---|---|
| holyarrs | every push to branch `homelab` | `<upstream version>-lab.<N>` | `1.3.25-lab.16` |
| wizarr | a release tag on `main` | `v<upstream version>-cav.<N>` | `v2026.10.1-cav.1` |
| seerr | a release tag on `develop` | `v<upstream version>-cav.<N>` | `v3.5.1-cav.1` |

The part before the suffix is the upstream release the build is based on.
`-lab.N` and `-cav.N` mark our builds. Images are published to the GitHub
Container Registry under this organization.

## Want to help?

Start with [CONTRIBUTING.md](https://github.com/cavnfox-lab/.github/blob/main/CONTRIBUTING.md).
Small pull requests are easiest to review. Fixes that would help everyone are
best offered to the upstream project too.
