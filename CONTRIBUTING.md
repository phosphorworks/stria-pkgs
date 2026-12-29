<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: CC0-1.0 -->

# Contributing to stria-pkgs

This page explains how to propose a change to stria-pkgs.
It also lists the licenses that apply to each part of the repository.

## Propose a change

1. Search for an existing issue in [workspace issues](https://github.com/phosphorworks/workspace/issues).
2. If no issue exists, open one from a [form](https://github.com/phosphorworks/workspace/issues/new/choose).
3. Fork this repository and create a branch from `main`.
4. Commit your changes with [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) and `git commit -s`.
5. Run `stria check .`, `stria test .`, and `stria fmt --check .` before you open a pull request.
6. Open a pull request against `main` and link the issue.

## Licenses

| Part of stria-pkgs | License |
| --- | --- |
| Library packages and their tests | LGPL-2.1-or-later |
| Generated Wayland protocol bindings | LGPL-2.1-or-later AND MIT (or LGPL-2.1-or-later AND HPND-sell-variant) |
| Example programs | GPL-3.0-or-later |
| Configuration files | CC0-1.0 |

Each file header states its license. Full license texts are in `LICENSES/`.
