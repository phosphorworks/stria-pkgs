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

This repository holds first-party pure-Stria libraries for XML, Wayland, X11, Vulkan, audio, codecs, fonts, BCn
textures, and LZMA. It also includes Unity containers, SDL3-style platform shells, 2D rendering, D-Bus, UI core,
widget kit, inspection engines, `.sui` markup, and a UI storybook. Every package is a member of the root Stria virtual workspace (`stria.toml`).
Apps consume individual packages through `git` dependencies with `subdir` or through local `path` overrides.

## Layout

| Path | What |
| --- | --- |
| `stria.toml` | Root Stria virtual workspace manifest |
| `pkgs/xml/` | Pure-Stria XML 1.0 and Namespaces 1.0 streaming pull parser, arena DOM, query helpers, and writer |
| `pkgs/wayland/` | Pure-Stria Wayland 1.26 client, protocol bindings, XKB parser, and Linux `evdev` gamepad support |
| `pkgs/wayland/tools/scanner/` | Pure-Stria Wayland XML protocol scanner built on `pkgs/xml` |
| `pkgs/x11/` | Pure-Stria zero-FFI X11R7.7 client (`stria_x11`) with MIT-SHM, DRI3/Present, RandR, XInput2, XKB, ICCCM/EWMH, and selection/XDND support |
| `pkgs/codecs/` | Pure-Stria PNG/APNG, Baseline and Progressive JPEG, VP8L/VP8 WebP, m77 planar, WAV/RF64, Ogg, Vorbis I, FSB5, and MP3 codecs |
| `pkgs/svg/` | Pure-Stria SVG parser, analytic anti-aliased RGBA8 software rasterizer, and quadratic Bezier vector extractor over `pkgs/xml` |
| `pkgs/vulkan/` | Pure-Stria Vulkan 1.2/1.3 dynamic loader, `vk.xml` bindings, GPU pipelines, Wayland/X11 WSI and DMA-BUF helpers, and headless offscreen rendering |
| `pkgs/vulkan/tools/scanner/` | Pure-Stria Khronos `vk.xml` registry scanner built on `pkgs/xml` |
| `pkgs/audio/` | Lock-free `@no_drop_alloc` real-time PCM mixer, spatial DSP, dynamic PipeWire and Linux ALSA `ioctl` backends, and deterministic offline renderer |
| `pkgs/font/` | Pure-Stria OpenType 1.9 (`glyf`, CFF, TTC) parser, `GSUB`/`GPOS`, BiDi, UAX #14, color emoji, variable fonts, `FontCatalog`, LCD/SDF/MSDF rasterizers, 4-bin atlas, and rich text layout |
| `pkgs/bcn/` | Pure-Stria Khronos/D3D BC1 through BC7 texture block codecs (BC1 to BC5, BC6H UF16/SF16, BC7 modes 0 to 7) and pixel conversion |
| `pkgs/lzma/` | Pure-Stria LZMA1, `.lzma` Alone (exact and streaming EOS), and XZ LZMA2 chunked encoder and decoder |
| `pkgs/unity/` | Pure-Stria UnityFS/UnityRaw/UnityWeb bundle, SerializedFile, TypeTree, and built-in asset readers built on `pkgs/lzma` and `pkgs/bcn` |
| `pkgs/platform/` | Pure-Stria SDL3-style window, input, `linear` GPU pass, audio, and frame-pacing layer over `pkgs/wayland`, `pkgs/x11`, `pkgs/vulkan`, and `pkgs/audio` (`STRIA_VIDEO_DRIVER` supported) |
| `pkgs/2d/` | Pure-Stria zero-GC 2D sprite, shape, curve, atlas, BMFont, SDF/MSDF text, and multi-frame Vulkan rendering library |
| `pkgs/ui/` | Pure-Stria zero-FFI UI engine (`stria_ui`) with SoA frames, layout, springs, input, themes, accessibility, `ShaderEffect`, SPIR-V cache, DMA-BUF leases, and audio FFT |
| `pkgs/ui_inspect/` | Pure-Stria headless UI calipers (`stria_ui_inspect`) with `FakeShell`, `OutlineText`, deterministic `Tape` replay, 18-rule layout linter, and draw audits |
| `pkgs/dbus/` | Pure-Stria zero-FFI D-Bus v0.43 wire protocol, `AF_UNIX` and `SCM_RIGHTS` transport, SASL `EXTERNAL` auth, match rules, XML introspection, and client/service connection |
| `pkgs/ui_dsl/` | Pure-Stria `.sui` declarative UI compiler, AOT code generator, register VM, reactive DAG, hot-reloader, SPIR-V validator, formatter, linter, and LSP server |
| `pkgs/ui_kit/` | Pure-Stria zero-FFI widget kit (`stria_ui_kit`) with 184 symbolic vector icons, controls, range inputs, text and `SecretSink` password fields, overlays, virtualized views, and desktop settings widgets |
| `pkgs/ui_storybook/` | Pure-Stria UI storybook (`stria_ui_storybook`) with 456 widget and `.sui` stories, interactive gallery shell, inline 18-rule lint overlay inspector, CLI tour runner, and offscreen PNG capture |
| `pkgs/ui_runtime/` | Pure-Stria full-stack UI runtime bridge (`stria_ui_runtime`) connecting `stria_ui`, `stria_2d`, `stria_vulkan`, `stria_platform`, `stria_font`, `stria_svg`, `stria_codecs`, `stria_dbus`, and `stria_ui_dsl` |
| `examples/hello_window/` | Standalone native ELF64 Wayland smoke-test client |
| `examples/hello_vulkan/` | Standalone native ELF64 Wayland and Vulkan rotating-triangle example |
| `examples/hello_platform/` | Standalone native ELF64 rotating-triangle example built on `pkgs/platform` |
| `examples/hello_2d/` | Standalone native ELF64 2D rendering showcase built on `pkgs/2d` and `pkgs/platform` |
| `LICENSES/` | Full SPDX license texts (`LGPL-2.1-or-later`, `MIT`, `HPND-sell-variant`, `GPL-3.0-or-later`, `CC0-1.0`) |

## Build and test

Run builds and tests through `../workspace/tools/run-slot` with `STRIA_STD_DIR` pointing at `../Stria/std`:

```sh
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria fmt --check .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria lint .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria check .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test .
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/xml
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/wayland
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/wayland/tools/scanner
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/x11
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/vulkan
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/vulkan/tools/scanner
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/audio
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/codecs
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/svg
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/font
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/bcn
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/lzma
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/unity
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/platform
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/2d
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui_inspect
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/dbus
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui_dsl
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui_kit
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui_storybook
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria test --backend=c pkgs/ui_runtime
```

Build the pure-Stria Wayland and Vulkan XML scanners and check generated bindings against installed XML files:

```sh
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native pkgs/wayland/tools/scanner -o /tmp/stria_wayland_scanner
/tmp/stria_wayland_scanner --check --out-dir pkgs/wayland/src/protocol
../workspace/tools/run-slot env STRIA_STD_DIR=../Stria/std ../Stria/build/stria build-native pkgs/vulkan/tools/scanner -o /tmp/stria_vk_scanner
/tmp/stria_vk_scanner --check --out-dir pkgs/vulkan/src/raw
```

## Rules

- Do not edit files under `pkgs/wayland/src/protocol/` or `pkgs/vulkan/src/raw/` by hand. Update the scanner in
  `pkgs/wayland/tools/scanner/` or `pkgs/vulkan/tools/scanner/` and run the compiled binary to regenerate them.
- Keep library packages free of Phosphor Works application names in code, tests, comments, and docs.
