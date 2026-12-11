<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cavnfox-lab/.github/main/profile/banner-dark.svg">
    <img src="https://raw.githubusercontent.com/cavnfox-lab/.github/main/profile/banner-light.svg" alt="cavnfox-lab: upstream apps plus a small patch set, built in the open" width="100%">
  </picture>
</p>

Welcome. This is the public side of a private homelab. We keep one
open-source app, HolyArrs, on its latest stable release, plus a few fixes of
our own, and we build our own images from it. The homelab itself is private;
nothing here deploys anything by itself.

- Found a bug in the app itself? Report it to the [upstream project](https://github.com/HolyArrs/HolyArrs).
- Found a bug that only shows up in our build? Open a pull request against the `homelab` branch of holyarrs.
- Want to help? Read [CONTRIBUTING.md](https://github.com/cavnfox-lab/.github/blob/main/CONTRIBUTING.md).

## Repositories

| Repository | What it is | Live |
|---|---|---|
| [holyarrs](https://github.com/cavnfox-lab/holyarrs) | Fork of [HolyArrs](https://github.com/HolyArrs/HolyArrs): the library manager, request site and invite system. Work happens on branch `homelab`. | [![image build](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/holyarrs/fork-image.yml?branch=homelab&label=image%20build)](https://github.com/cavnfox-lab/holyarrs/actions/workflows/fork-image.yml?query=branch%3Ahomelab) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/holyarrs/homelab?label=last%20commit)](https://github.com/cavnfox-lab/holyarrs/commits/homelab) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/holyarrs?label=open%20PRs)](https://github.com/cavnfox-lab/holyarrs/pulls) |
| [.github](https://github.com/cavnfox-lab/.github) | This profile, the contributor defaults and the tests for the status script. | [![tests](https://img.shields.io/github/actions/workflow/status/cavnfox-lab/.github/test.yml?branch=main&label=tests)](https://github.com/cavnfox-lab/.github/actions/workflows/test.yml) [![last commit](https://img.shields.io/github/last-commit/cavnfox-lab/.github/main?label=last%20commit)](https://github.com/cavnfox-lab/.github/commits/main) [![open PRs](https://img.shields.io/github/issues-pr/cavnfox-lab/.github?label=open%20PRs)](https://github.com/cavnfox-lab/.github/pulls) |

## Status

The badges above are drawn live on every page view. The table below is
rewritten once a day by a workflow in this repository. It compares holyarrs
with the latest stable release of its upstream project.

<!-- status:start -->
| Repository | Role | Branch | Upstream | Based on | Upstream stable | Latest build | Built | Open PRs | Status |
|---|---|---|---|---|---|---|---|---|---|
| [holyarrs](https://github.com/cavnfox-lab/holyarrs) | Library manager, requests and invites | `homelab` | [HolyArrs/HolyArrs](https://github.com/HolyArrs/HolyArrs) | 1.3.32 | [1.3.32](https://github.com/HolyArrs/HolyArrs/releases/tag/1.3.32) (current) | [1.3.32-lab.28](https://github.com/cavnfox-lab/holyarrs/actions/runs/48827049373) | 2026-12-11 | [0](https://github.com/cavnfox-lab/holyarrs/pulls) | Deployed |
| [.github](https://github.com/cavnfox-lab/.github) | This profile and its tests | `main` | — | — | — | [tests passed](https://github.com/cavnfox-lab/.github/actions/runs/47537660682) | 2026-12-05 | [0](https://github.com/cavnfox-lab/.github/pulls) | Active |
| [notcinema-bot](https://github.com/cavnfox-lab/notcinema-bot) | Not described yet | `main` | — | — | — | — | — | [0](https://github.com/cavnfox-lab/notcinema-bot/pulls) | — |
| [silo-server](https://github.com/cavnfox-lab/silo-server) | Not described yet | `main` | — | — | — | — | — | [0](https://github.com/cavnfox-lab/silo-server/pulls) | — |
| [silo-tv](https://github.com/cavnfox-lab/silo-tv) | Not described yet | `main` | — | — | — | — | — | [0](https://github.com/cavnfox-lab/silo-tv/pulls) | — |

Updated 2026-12-11 UTC by the [profile workflow](https://github.com/cavnfox-lab/.github/actions/workflows/profile-status.yml).
<!-- status:end -->

## How changes flow

1. **Branch.** Branch from `homelab` in holyarrs: maintainers in the repository,
   everyone else in a fork.
2. **Pull request.** Open a pull request to `homelab`. Keep it to one fix or
   feature.
3. **Checks.** A quick check runs on every pull request to `homelab`: vet, a
   compile and an image build, about three minutes. The full test suite runs
   when the pull request has the label `full-tests`. Pull requests from
   outside contributors wait for approval before any workflow runs.
4. **A maintainer merges.** In holyarrs the maintainers team merges. In this
   repository the owner does.
5. **Image build.** Every merge to `homelab` builds a new image.
6. **The homelab picks it up.** The private homelab pins each image by its
   digest and moves the pin itself. A new build runs there only after that.

Upstream releases are merged in, never rebased, so holyarrs keeps upstream's
history. A daily workflow does it by itself: when upstream ships a new stable
release it merges it into `homelab`, checks the result and starts the image
build. If the release conflicts with our patches it stops, and a maintainer
merges that release by hand.

## How builds are named

Every push to branch `homelab` builds an image tagged
`<upstream version>-lab.<N>`. Example: `1.3.25-lab.16`.

The part before the suffix is the upstream release the build is based on.
`-lab.N` marks our build; N counts builds. Images are published to the GitHub
Container Registry under this organization.

## Want to help?

Start with [CONTRIBUTING.md](https://github.com/cavnfox-lab/.github/blob/main/CONTRIBUTING.md).
Small pull requests are easiest to review. Fixes that would help everyone are
best offered to the upstream project too.
