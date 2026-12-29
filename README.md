<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# stria-pkgs

This repository provides first-party pure-Stria library packages for XML parsing, Linux windowing, graphics, audio, and
media codecs.
Every package builds as a member of the root Stria virtual workspace.

## Libraries

| Library | Directory | Status | Description |
| --- | --- | --- | --- |
| `stria_xml` | `stria-xml/` | Active | Provides a pure-Stria XML 1.0 and Namespaces 1.0 streaming parser, arena DOM, query API, and writer. |
| `stria_wayland` | `stria-wayland/` | Active | Provides a pure-Stria Wayland 1.26 client, protocol bindings, an XKB keymap parser, and Linux `evdev` gamepad support. |
| `stria_codecs` | `stria-codecs/` | Placeholder | Reserves a package slot for pure-Stria image and audio codecs. |
| `stria_vulkan` | `stria-vulkan/` | Placeholder | Reserves a package slot for a pure-Stria Vulkan loader and rendering helpers. |
| `stria_audio` | `stria-audio/` | Placeholder | Reserves a package slot for a lock-free real-time PCM mixer and Linux audio backend. |

## Build

Set `STRIA_STD_DIR` to the Stria standard library directory and run the `stria` compiler from the repository root:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria check .
STRIA_STD_DIR=../Stria/std ../Stria/build/stria test .
```

Build the pure-Stria Wayland protocol scanner (`stria-wayland/tools/scanner`, built on `stria-xml`) and verify generated
bindings:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native stria-wayland/tools/scanner -o /tmp/stria_wayland_scanner
/tmp/stria_wayland_scanner --check --out-dir stria-wayland/src/protocol
```

Build the standalone Wayland example binary:

```sh
STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native stria-wayland/examples/hello_window -o /tmp/hello_window
```

## Use from an app

Add a package from this repository to your `stria.toml` with a pinned `git` commit and `subdir`:

```toml
[dependencies]
wayland = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "stria-wayland" }
xml = { git = "https://github.com/phosphorworks/stria-pkgs", rev = "<40-char-commit-sha>", subdir = "stria-xml" }
```

To test against a local sibling checkout, pass `--override` on the command line or use a `path` dependency:

```sh
stria check . --override wayland=../stria-pkgs/stria-wayland
```

```toml
[dependencies]
wayland = { path = "../stria-pkgs/stria-wayland" }
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for pull request rules, commit sign-off, and licensing details.

## License

Library packages, their tests, and the protocol scanner use LGPL-2.1-or-later. Generated Wayland protocol bindings also
include MIT or HPND-sell-variant terms from upstream Wayland XML files. Example programs use GPL-3.0-or-later.
Configuration files use CC0-1.0. Full license texts are in `LICENSES/`.
