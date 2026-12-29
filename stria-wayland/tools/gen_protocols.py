#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Phosphor Works Team
# SPDX-License-Identifier: LGPL-2.1-or-later

"""Deterministic Wayland XML -> pure Stria protocol binding generator.

Reads canonical Wayland 1.26.0 + wayland-protocols 1.50 XML specifications from
/usr/share/wayland and /usr/share/wayland-protocols and emits modular,
strongly-typed Stria modules under src/protocol/{core,xdg,wp,zwp}/.
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

STRIA_KEYWORDS = {
    "module", "import", "cimport", "cppimport", "as", "pub", "fn", "struct",
    "table", "enum", "type", "distinct", "trait", "impl", "cap", "capset",
    "const", "test", "overlay", "view", "linear", "cold", "in", "inout",
    "move", "mut", "par", "own", "once", "err", "needs", "fails", "requires",
    "ensures", "let", "var", "if", "else", "match", "for", "independent",
    "loop", "break", "continue", "return", "fail", "defer", "errdefer",
    "with", "scope", "weak_section", "upgrade", "trust", "catch", "and",
    "or", "true", "false", "zeroed", "Self",
}

PROTOCOLS: list[tuple[str, str]] = [
    # Core (wayland 1.26.0)
    ("core", "/usr/share/wayland/wayland.xml"),
    # XDG shell & desktop (wayland-protocols 1.50)
    ("xdg/shell", "/usr/share/wayland-protocols/stable/xdg-shell/xdg-shell.xml"),
    ("xdg/decoration", "/usr/share/wayland-protocols/unstable/xdg-decoration/xdg-decoration-unstable-v1.xml"),
    ("xdg/activation", "/usr/share/wayland-protocols/staging/xdg-activation/xdg-activation-v1.xml"),
    ("xdg/toplevel_icon", "/usr/share/wayland-protocols/staging/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml"),
    ("xdg/toplevel_tag", "/usr/share/wayland-protocols/staging/xdg-toplevel-tag/xdg-toplevel-tag-v1.xml"),
    # WP stable & staging protocols (wayland-protocols 1.50)
    ("wp/viewporter", "/usr/share/wayland-protocols/stable/viewporter/viewporter.xml"),
    ("wp/fractional_scale", "/usr/share/wayland-protocols/staging/fractional-scale/fractional-scale-v1.xml"),
    ("wp/cursor_shape", "/usr/share/wayland-protocols/staging/cursor-shape/cursor-shape-v1.xml"),
    ("wp/linux_drm_syncobj", "/usr/share/wayland-protocols/staging/linux-drm-syncobj/linux-drm-syncobj-v1.xml"),
    ("wp/presentation_time", "/usr/share/wayland-protocols/stable/presentation-time/presentation-time.xml"),
    ("wp/tearing_control", "/usr/share/wayland-protocols/staging/tearing-control/tearing-control-v1.xml"),
    ("wp/fifo", "/usr/share/wayland-protocols/staging/fifo/fifo-v1.xml"),
    ("wp/commit_timing", "/usr/share/wayland-protocols/staging/commit-timing/commit-timing-v1.xml"),
    ("wp/pointer_warp", "/usr/share/wayland-protocols/staging/pointer-warp/pointer-warp-v1.xml"),
    ("wp/color_management", "/usr/share/wayland-protocols/staging/color-management/color-management-v1.xml"),
    ("wp/alpha_modifier", "/usr/share/wayland-protocols/staging/alpha-modifier/alpha-modifier-v1.xml"),
    ("wp/content_type", "/usr/share/wayland-protocols/staging/content-type/content-type-v1.xml"),
    ("wp/single_pixel_buffer", "/usr/share/wayland-protocols/staging/single-pixel-buffer/single-pixel-buffer-v1.xml"),
    # ZWP protocols (DMA-BUF v6, input, constraints, idle, clipboard, IME)
    ("zwp/linux_dmabuf", "/usr/share/wayland-protocols/stable/linux-dmabuf/linux-dmabuf-v1.xml"),
    ("zwp/relative_pointer", "/usr/share/wayland-protocols/unstable/relative-pointer/relative-pointer-unstable-v1.xml"),
    ("zwp/pointer_constraints", "/usr/share/wayland-protocols/unstable/pointer-constraints/pointer-constraints-unstable-v1.xml"),
    ("zwp/idle_inhibit", "/usr/share/wayland-protocols/unstable/idle-inhibit/idle-inhibit-unstable-v1.xml"),
    ("zwp/primary_selection", "/usr/share/wayland-protocols/unstable/primary-selection/primary-selection-unstable-v1.xml"),
    ("zwp/text_input_v3", "/usr/share/wayland-protocols/unstable/text-input/text-input-unstable-v3.xml"),
]

KNOWN_IFACES = {
    "wl_display", "wl_registry", "wl_callback", "wl_compositor", "wl_shm_pool",
    "wl_shm", "wl_buffer", "wl_data_offer", "wl_data_source", "wl_data_device",
    "wl_data_device_manager", "wl_shell", "wl_shell_surface", "wl_surface",
    "wl_seat", "wl_pointer", "wl_keyboard", "wl_touch", "wl_output",
    "wl_region", "wl_subcompositor", "wl_subsurface", "wl_fixes",
    "xdg_wm_base", "xdg_positioner", "xdg_surface", "xdg_toplevel", "xdg_popup",
    "zxdg_decoration_manager_v1", "zxdg_toplevel_decoration_v1",
    "xdg_activation_v1", "xdg_activation_token_v1",
    "xdg_toplevel_icon_manager_v1", "xdg_toplevel_icon_v1",
    "xdg_toplevel_tag_manager_v1",
    "wp_viewporter", "wp_viewport",
    "wp_fractional_scale_manager_v1", "wp_fractional_scale_v1",
    "wp_cursor_shape_manager_v1", "wp_cursor_shape_device_v1",
    "wp_linux_drm_syncobj_manager_v1", "wp_linux_drm_syncobj_timeline_v1", "wp_linux_drm_syncobj_surface_v1",
    "wp_presentation", "wp_presentation_feedback",
    "wp_tearing_control_manager_v1", "wp_tearing_control_v1",
    "wp_fifo_manager_v1", "wp_fifo_v1",
    "wp_commit_timing_manager_v1", "wp_commit_timer_v1",
    "wp_pointer_warp_v1",
    "wp_alpha_modifier_v1", "wp_alpha_modifier_surface_v1",
    "wp_content_type_manager_v1", "wp_content_type_v1",
    "wp_single_pixel_buffer_manager_v1",
    "wp_color_manager_v1", "wp_color_management_output_v1", "wp_color_management_surface_v1",
    "wp_color_management_surface_feedback_v1", "wp_image_description_creator_icc_v1",
    "wp_image_description_creator_params_v1", "wp_image_description_v1",
    "wp_image_description_info_v1", "wp_image_description_reference_v1",
    "zwp_linux_dmabuf_v1", "zwp_linux_buffer_params_v1", "zwp_linux_dmabuf_feedback_v1",
    "zwp_relative_pointer_manager_v1", "zwp_relative_pointer_v1",
    "zwp_pointer_constraints_v1", "zwp_locked_pointer_v1", "zwp_confined_pointer_v1",
    "zwp_idle_inhibit_manager_v1", "zwp_idle_inhibitor_v1",
    "zwp_primary_selection_device_manager_v1", "zwp_primary_selection_device_v1",
    "zwp_primary_selection_offer_v1", "zwp_primary_selection_source_v1",
    "zwp_text_input_v3", "zwp_text_input_manager_v3",
}


def sanitize_ident(name: str) -> str:
    if name in STRIA_KEYWORDS:
        return f"{name}_arg"
    if name and name[0].isdigit():
        return f"n_{name}"
    return name


def to_pascal(snake: str) -> str:
    parts = [p for p in snake.split("_") if p]
    return "".join(p[0].upper() + p[1:] for p in parts)


def to_upper(snake: str) -> str:
    return snake.upper()


def iface_tag_expr(iface_name: str | None) -> str:
    if iface_name and iface_name in KNOWN_IFACES:
        return f"wt.IFACE_{iface_name.upper()}"
    return "wt.IFACE_UNKNOWN"


def parse_enum_val(raw: str) -> tuple[str, str]:
    raw = raw.strip()
    if raw.startswith("-"):
        val = int(raw, 0)
        return ("i32", f"{val}i32")
    val = int(raw, 0)
    return ("u32", f"0x{val:X}u32" if raw.startswith(("0x", "0X")) else f"{val}u32")


def req_arg_stria_type(arg: ET.Element) -> str:
    t = arg.attrib["type"]
    allow_null = arg.attrib.get("allow-null") == "true"
    if t == "int":
        return "i32"
    if t == "uint":
        return "u32"
    if t == "fixed":
        return "wt.Fixed"
    if t == "object":
        return "u32"
    if t == "string":
        return "Option[Str]" if allow_null else "Str"
    if t == "array":
        return "view [u8]"
    if t == "fd":
        return "i32"
    raise ValueError(f"Unsupported req arg type: {t}")


def evt_field_stria_type(arg: ET.Element) -> str:
    t = arg.attrib["type"]
    allow_null = arg.attrib.get("allow-null") == "true"
    if t == "int":
        return "i32"
    if t == "uint":
        return "u32"
    if t == "fixed":
        return "wt.Fixed"
    if t in ("object", "new_id"):
        return "u32"
    if t == "string":
        return "Option[String]" if allow_null else "String"
    if t == "array":
        return "Vec[u8]"
    if t == "fd":
        return "i32"
    raise ValueError(f"Unsupported evt arg type: {t}")


def generate_module(mod_rel: str, xml_path: Path) -> str:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    proto_name = root.attrib["name"]

    out: list[str] = []
    out.append("// SPDX-FileCopyrightText: 2026 Phosphor Works Team")
    out.append("// SPDX-License-Identifier: LGPL-2.1-or-later")
    out.append("")
    out.append(f"// Generated from canonical Wayland XML: {xml_path.name} (protocol '{proto_name}').")
    out.append("// Do not edit by hand; regenerate via tools/gen_protocols.py.")
    out.append("")
    out.append(f"module protocol/{mod_rel}")
    out.append("")
    out.append("import net/connection as conn_mod")
    out.append("import net/transport as tr")
    out.append("import wire/codec as wc")
    out.append("import wire/types as wt")
    out.append("")

    interfaces = root.findall("interface")
    for iface in interfaces:
        iname = iface.attrib["name"]
        iver = int(iface.attrib["version"])
        iupper = to_upper(iname)
        ipascal = to_pascal(iname)

        out.append("// ============================================================================")
        out.append(f"// Interface: {iname} (v{iver})")
        out.append("// ============================================================================")
        out.append("")
        out.append(f'pub const {iupper}_INTERFACE: Str = "{iname}"')
        out.append(f"pub const {iupper}_VERSION: u32 = {iver}u32")

        requests = iface.findall("request")
        events = iface.findall("event")
        enums = iface.findall("enum")

        for op, req in enumerate(requests):
            rname = req.attrib["name"]
            out.append(f"pub const {iupper}_REQ_{to_upper(rname)}: u16 = {op}u16")
        for op, evt in enumerate(events):
            ename = evt.attrib["name"]
            out.append(f"pub const {iupper}_EVT_{to_upper(ename)}: u16 = {op}u16")

        for en in enums:
            en_name = en.attrib["name"]
            en_upper = to_upper(en_name)
            for entry in en.findall("entry"):
                entry_name = entry.attrib["name"]
                ty, lit = parse_enum_val(entry.attrib["value"])
                out.append(f"pub const {iupper}_{en_upper}_{to_upper(entry_name)}: {ty} = {lit}")
        out.append("")

        for op, req in enumerate(requests):
            rname = req.attrib["name"]
            fn_name = f"{iname}_{rname}"
            is_destructor = req.attrib.get("type") == "destructor"
            args = req.findall("arg")

            new_id_args = [a for a in args if a.attrib["type"] == "new_id"]
            has_typed_new_id = len(new_id_args) == 1 and "interface" in new_id_args[0].attrib
            has_untyped_new_id = len(new_id_args) == 1 and "interface" not in new_id_args[0].attrib

            params: list[str] = ["inout conn: conn_mod.Connection", "self_id: u32"]
            for a in args:
                t = a.attrib["type"]
                aname = sanitize_ident(a.attrib["name"])
                if t == "new_id":
                    if "interface" in a.attrib:
                        continue
                    params.append("interface_name: Str")
                    params.append("interface_tag: u32")
                    params.append("version: u32")
                else:
                    params.append(f"{aname}: {req_arg_stria_type(a)}")

            ret_str = " -> u32" if (has_typed_new_id or has_untyped_new_id) else ""
            out.append(f"pub fn {fn_name}(")
            for p in params:
                out.append(f"    {p},")
            out.append(f"){ret_str} needs Alloc fails conn_mod.ConnError {{")

            if has_typed_new_id:
                target_iface = new_id_args[0].attrib["interface"]
                tag_expr = iface_tag_expr(target_iface)
                out.append("    let parent_ver = match conn_mod.Connection.lookup_object(in conn, self_id) {")
                out.append("        .Some(e) => e.version,")
                out.append("        .None => 1u32,")
                out.append("    }")
                out.append(f"    let new_id = conn_mod.Connection.alloc_id(inout conn, {tag_expr}, parent_ver)?")
            elif has_untyped_new_id:
                out.append("    let new_id = conn_mod.Connection.alloc_id(inout conn, interface_tag, version)?")

            out.append("    var w = wc.MsgWriter.new()")
            out.append(f"    let start = wc.MsgWriter.begin(inout w, self_id, {iupper}_REQ_{to_upper(rname)})")
            for a in args:
                t = a.attrib["type"]
                aname = sanitize_ident(a.attrib["name"])
                allow_null = a.attrib.get("allow-null") == "true"
                if t == "int":
                    out.append(f"    wc.MsgWriter.put_i32(inout w, {aname})")
                elif t == "uint":
                    out.append(f"    wc.MsgWriter.put_u32(inout w, {aname})")
                elif t == "fixed":
                    out.append(f"    wc.MsgWriter.put_fixed(inout w, {aname})")
                elif t == "object":
                    out.append(f"    wc.MsgWriter.put_object(inout w, {aname})")
                elif t == "string":
                    if allow_null:
                        out.append(f"    wc.MsgWriter.put_opt_str(inout w, {aname})")
                    else:
                        out.append(f"    wc.MsgWriter.put_str(inout w, {aname})")
                elif t == "array":
                    out.append(f"    wc.MsgWriter.put_array(inout w, {aname})")
                elif t == "fd":
                    out.append(f"    wc.MsgWriter.put_fd(inout w, {aname})")
                elif t == "new_id":
                    if "interface" in a.attrib:
                        out.append("    wc.MsgWriter.put_new_id(inout w, new_id)")
                    else:
                        out.append("    wc.MsgWriter.put_new_id_untyped(inout w, interface_name, version, new_id)")

            out.append(f"    wc.MsgWriter.finish(inout w, start, self_id, {iupper}_REQ_{to_upper(rname)}) catch |e| {{")
            out.append("        fail conn_mod.ConnError.Wire(e)")
            out.append("    }")
            out.append("    conn_mod.Connection.send_writer(inout conn, in w)?")
            if is_destructor:
                out.append("    conn_mod.Connection.mark_destroyed(inout conn, self_id)")
            if has_typed_new_id or has_untyped_new_id:
                out.append("    new_id")
            out.append("}")
            out.append("")

        if events:
            for evt in events:
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                args = evt.findall("arg")
                if args:
                    out.append(f"pub struct {ipascal}{epascal}Event {{")
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        out.append(f"    {fname}: {evt_field_stria_type(a)},")
                    out.append("}")
                    out.append("")

            out.append(f"pub enum {ipascal}Event {{")
            for evt in events:
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                args = evt.findall("arg")
                if args:
                    out.append(f"    {epascal}({ipascal}{epascal}Event),")
                else:
                    out.append(f"    {epascal},")
            out.append("}")
            out.append("")

            out.append(f"pub fn {iname}_decode_event(")
            out.append("    inout conn: conn_mod.Connection,")
            out.append("    in msg: tr.RawMessage,")
            out.append(f") -> {ipascal}Event needs Alloc fails conn_mod.ConnError {{")
            out.append("    var r = wc.MsgReader.new(Vec.as_slice(msg.payload))")
            for op, evt in enumerate(events):
                ename = evt.attrib["name"]
                epascal = to_pascal(ename)
                args = evt.findall("arg")
                cond = "if" if op == 0 else "} else if"
                out.append(f"    {cond} msg.opcode == {iupper}_EVT_{to_upper(ename)} {{")
                if not args:
                    out.append("        let _ = r.pos")
                    out.append(f"        return {ipascal}Event.{epascal}")
                else:
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        t = a.attrib["type"]
                        allow_null = a.attrib.get("allow-null") == "true"
                        if t == "int":
                            out.append(f"        let f_{fname} = wc.MsgReader.get_i32(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "uint":
                            out.append(f"        let f_{fname} = wc.MsgReader.get_u32(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "fixed":
                            out.append(f"        let f_{fname} = wc.MsgReader.get_fixed(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "object":
                            out.append(f"        let f_{fname} = wc.MsgReader.get_object(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "new_id":
                            target_iface = a.attrib.get("interface")
                            tag_expr = iface_tag_expr(target_iface)
                            out.append(f"        let f_{fname} = wc.MsgReader.get_new_id(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                            out.append(f"        if f_{fname} >= wt.SERVER_ID_MIN {{")
                            out.append("            let p_ver = match conn_mod.Connection.lookup_object(in conn, msg.object_id) {")
                            out.append("                .Some(e) => e.version,")
                            out.append("                .None => 1u32,")
                            out.append("            }")
                            out.append(f"            conn_mod.Connection.register_server_id(inout conn, f_{fname}, {tag_expr}, p_ver)?")
                            out.append("        }")
                        elif t == "string":
                            if allow_null:
                                out.append(f"        let f_{fname} = wc.MsgReader.get_opt_str(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                            else:
                                out.append(f"        let f_{fname} = wc.MsgReader.get_str(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "array":
                            out.append(f"        let f_{fname} = wc.MsgReader.get_array(inout r) catch |e| {{ fail conn_mod.ConnError.Wire(e) }}")
                        elif t == "fd":
                            out.append(f"        let f_{fname} = conn_mod.Connection.pop_fd(inout conn)?")
                    out.append(f"        return {ipascal}Event.{epascal}({ipascal}{epascal}Event.{{")
                    for a in args:
                        fname = sanitize_ident(a.attrib["name"])
                        t = a.attrib["type"]
                        needs_move = t in ("string", "array")
                        val_expr = f"move f_{fname}" if needs_move else f"f_{fname}"
                        out.append(f"            {fname}: {val_expr},")
                    out.append("        })")
            out.append("    }")
            out.append("    let _ = r.pos")
            out.append("    fail conn_mod.ConnError.Wire(wt.WireError.UnknownOpcode)")
            out.append("}")
            out.append("")

    return "\n".join(out) + "\n"


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    proto_dir = repo_root / "src" / "protocol"

    total_ifaces = 0
    total_reqs = 0
    total_evts = 0
    for mod_rel, xml_str in PROTOCOLS:
        xml_path = Path(xml_str)
        if not xml_path.exists():
            print(f"error: missing Wayland XML: {xml_path}", file=sys.stderr)
            return 1
        tree = ET.parse(xml_path)
        root = tree.getroot()
        ifaces = root.findall("interface")
        total_ifaces += len(ifaces)
        total_reqs += sum(len(i.findall("request")) for i in ifaces)
        total_evts += sum(len(i.findall("event")) for i in ifaces)

        code = generate_module(mod_rel, xml_path)
        out_path = proto_dir / f"{mod_rel}.stria"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(code, encoding="utf-8")
        print(f"generated {out_path.relative_to(repo_root)} ({len(ifaces)} interfaces, {len(code.splitlines())} lines)")

    print(f"TOTAL: {len(PROTOCOLS)} protocols, {total_ifaces} interfaces, {total_reqs} requests, {total_evts} events")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
