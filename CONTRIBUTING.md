# Contributing to cavnfox-lab

These are the default notes for repositories in this organization that have no
CONTRIBUTING file of their own. The forks also carry upstream's contributing
guide; for changes to the app itself, follow upstream's guide.

## How work flows

1. Branch from the fork's working branch (`homelab` in holyarrs, `main` in
   wizarr, `develop` in seerr). Name it `fix/<short-topic>` or
   `feat/<short-topic>`.
2. Open a pull request back to that working branch. Keep it small: one fix or
   feature per PR.
3. The required checks must pass and the owner (or the code owner) approves.
4. Merging does not deploy anything. A merged change reaches the homelab only
   after a new image is built and the homelab is updated to it.

## Keep forks easy to sync

- Change as few upstream files as you can; upstream releases are merged in
  regularly and every touched line can conflict.
- New workflows in a fork get a `fork-` prefix so they never collide with an
  upstream workflow of the same name.
- Do not edit upstream's README, release workflows or translations in a fork.

## Never

- Commit secrets, tokens, hostnames or addresses of any private system.
- Force-push or delete shared branches.
- Use `pull_request_target` to run code from a pull request.
