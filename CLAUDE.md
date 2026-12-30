<!-- SPDX-FileCopyrightText: 2026 Phosphor Works Team -->
<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

<!-- BEGIN shared: tools/sync writes this block from workspace/sync/claude-header.md. Change it there. -->
# stria-pkgs

This file has two parts. The rules that every phosphor-works repository follows come first, from the conventions of
the workspace repository, imported below. The sections after them belong to this repository only: what it is, its
layout, how to build and test it, and its own rules, code, skills and agents, and links to the other repositories.
A section here does not repeat a convention. When a section and the conventions disagree, change one of them so
that they agree.

The Claude Code tooling comes from the plugins that `.claude/settings.json` enables and `workspace/tools/setup`
installs. The `phosphor-works` plugin has the command guard, the shared skills (`phosphor-works:build`, `debug`,
`code-audit`, `record-lesson`, `new-repo`), the shared reviewers, and the lesson index, which adds the lessons that
fit each prompt.

@../workspace/claude/conventions.md
<!-- END shared -->

## Overview

First-party pure-Stria library packages for XML, Wayland, Vulkan, audio, codecs, fonts, BCn textures, LZMA, Unity
containers, SDL3-style platform shells, and 2D rendering.
Every package is a member of the root Stria virtual workspace (`stria.toml`).
Apps consume individual packages through `git` dependencies with `subdir` or through local `path` overrides.

## Layout

| Path | What |
| --- | --- |
| `stria.toml` | Root Stria virtual workspace manifest |
| `stria-xml/` | Pure-Stria XML 1.0 and Namespaces 1.0 streaming pull parser, arena DOM, query helpers, and writer |
| `stria-wayland/` | Pure-Stria Wayland 1.26 client, protocol bindings, XKB parser, and Linux `evdev` gamepad support |
| `stria-wayland/tools/scanner/` | Pure-Stria Wayland XML protocol scanner built on `stria-xml` |
| `stria-wayland/examples/hello_window/` | Standalone native ELF64 Wayland smoke-test client |
| `stria-codecs/` | Pure-Stria PNG Third Edition (with APNG), m77 planar, WAV/RF64, Ogg RFC 3533, Vorbis I, and FSB5 codecs |
| `stria-vulkan/` | Pure-Stria Vulkan 1.2/1.3 dynamic loader, `vk.xml` bindings, GPU pipelines, WSI/DMA-BUF helpers, and headless offscreen rendering |
| `stria-vulkan/tools/vk_scanner/` | Pure-Stria Khronos `vk.xml` registry scanner built on `stria-xml` |
| `stria-vulkan/examples/hello_vulkan/` | Standalone native ELF64 Wayland and Vulkan rotating-triangle example |
| `stria-audio/` | Lock-free `@no_drop_alloc` real-time PCM mixer, spatial DSP, dynamic PipeWire and Linux ALSA `ioctl` backends, and deterministic offline renderer |
| `stria-font/` | Pure-Stria OpenType 1.9 (`glyf`, CFF Type 2, TTC) parser, `cmap`/`kern`/`GPOS`, analytic/SDF/MSDF rasterizers, skyline glyph atlas, and text layout |
| `stria-bcn/` | Pure-Stria Khronos/D3D BC1 through BC7 texture block codecs (BC1–BC5, BC6H UF16/SF16, BC7 modes 0–7) and pixel conversion |
| `stria-lzma/` | Pure-Stria LZMA1, `.lzma` Alone (exact and streaming EOS), and XZ LZMA2 chunked encoder and decoder |
| `stria-unity/` | Pure-Stria UnityFS/UnityRaw/UnityWeb bundle, SerializedFile, TypeTree, and built-in asset readers built on `stria-lzma` and `stria-bcn` |
| `stria-platform/` | Pure-Stria SDL3-style window, input, `linear` GPU pass, audio, and frame-pacing platform layer over `stria-wayland`, `stria-vulkan`, and `stria-audio` |
| `stria-platform/examples/hello_platform/` | Standalone native ELF64 rotating-triangle example built on `stria-platform` |
| `stria-2d/` | Pure-Stria zero-GC 2D sprite, shape, curve, atlas, BMFont, SDF/MSDF text, and multi-frame Vulkan rendering library |
| `stria-2d/examples/hello_2d/` | Standalone native ELF64 2D rendering showcase built on `stria-2d` and `stria-platform` |
| `LICENSES/` | Full SPDX license texts (`LGPL-2.1-or-later`, `MIT`, `HPND-sell-variant`, `GPL-3.0-or-later`, `CC0-1.0`) |

## Build and test

Run builds and tests through `../workspace/tools/run-slot` with `STRIA_STD_DIR` pointing at `../Stria/std`:

```sh
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria fmt --check .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria lint .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria check .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-xml
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-wayland
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-wayland/tools/scanner
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-vulkan
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-vulkan/tools/vk_scanner
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-audio
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-codecs
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-font
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-bcn
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-lzma
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-unity
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-platform
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c stria-2d
```

Build the pure-Stria Wayland and Vulkan XML scanners and check generated bindings against installed XML files:

```sh
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native stria-wayland/tools/scanner -o /tmp/stria_wayland_scanner
/tmp/stria_wayland_scanner --check --out-dir stria-wayland/src/protocol
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native stria-vulkan/tools/vk_scanner -o /tmp/stria_vk_scanner
/tmp/stria_vk_scanner --check --out-dir stria-vulkan/src/raw
```

## Rules

- Do not edit files under `stria-wayland/src/protocol/` or `stria-vulkan/src/raw/` by hand. Update the scanner in
  `stria-wayland/tools/scanner/` or `stria-vulkan/tools/vk_scanner/` and run the compiled binary to regenerate them.
- Keep library packages free of Phosphor Works application names in code, tests, comments, and docs.
