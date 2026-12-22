#!/usr/bin/env python3
"""
wal-wlogout.py
Generates wlogout layout, style.css, and SVG icons synchronized with pywal colors.
"""

import json
import os
import sys

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def main():
    home = os.path.expanduser("~")
    colors_file = os.path.join(home, ".cache/wal/colors.json")
    wlogout_dir = os.path.join(home, ".config/wlogout")
    icons_dir = os.path.join(wlogout_dir, "icons")
    
    os.makedirs(icons_dir, exist_ok=True)

    # Fallback default colors if pywal colors.json is missing
    colors = {
        "color0": "#1e1e2e",
        "color1": "#f38ba8",
        "color2": "#a6e3a1",
        "color3": "#f9e2af",
        "color4": "#89b4fa",
        "color5": "#f5c2e7",
        "color6": "#94e2d5",
        "color7": "#cdd6f4",
        "color8": "#585b70"
    }
    fg = "#cdd6f4"
    bg = "#1e1e2e"

    if os.path.isfile(colors_file):
        try:
            with open(colors_file, "r") as f:
                data = json.load(f)
                colors = data.get("colors", colors)
                special = data.get("special", {})
                fg = special.get("foreground", colors.get("color7", fg))
                bg = special.get("background", colors.get("color0", bg))
        except Exception as e:
            print(f"Warning: Could not read colors.json ({e}), using fallbacks.")

    c0 = colors.get("color0", bg)
    c1 = colors.get("color1", "#e06c75")
    c2 = colors.get("color2", "#98c379")
    c3 = colors.get("color3", "#e5c07b")
    c4 = colors.get("color4", "#61afef")
    c5 = colors.get("color5", "#c678dd")
    c6 = colors.get("color6", "#56b6c2")
    c7 = colors.get("color7", fg)
    c8 = colors.get("color8", "#abb2bf")

    c0_rgb = hex_to_rgb(c0)
    c4_rgb = hex_to_rgb(c4)
    c1_rgb = hex_to_rgb(c1)

    # SVG Icon templates
    # We define crisp, modern vector paths (24x24 viewBox)
    svg_defs = {
        "lock": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="3" y="11" width="18" height="11" rx="2" ry="2" fill="{fg}" fill-opacity="0.12"/>
  <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
  <circle cx="12" cy="16" r="1.5" fill="{c4}"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="3" y="11" width="18" height="11" rx="2" ry="2" fill="{c0}" fill-opacity="0.2"/>
  <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
  <circle cx="12" cy="16" r="1.5" fill="{c0}"/>
</svg>'''
        },
        "logout": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
  <polyline points="16 17 21 12 16 7" stroke="{c4}"/>
  <line x1="21" y1="12" x2="9" y2="12" stroke="{c4}"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
  <polyline points="16 17 21 12 16 7"/>
  <line x1="21" y1="12" x2="9" y2="12"/>
</svg>'''
        },
        "suspend": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" fill="{c4}" fill-opacity="0.15"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" fill="{c0}" fill-opacity="0.25"/>
</svg>'''
        },
        "hibernate": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <line x1="12" y1="2" x2="12" y2="22"/>
  <line x1="2" y1="12" x2="22" y2="12"/>
  <line x1="5" y1="5" x2="19" y2="19"/>
  <line x1="19" y1="5" x2="5" y2="19"/>
  <circle cx="12" cy="12" r="2.5" fill="{c4}"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <line x1="12" y1="2" x2="12" y2="22"/>
  <line x1="2" y1="12" x2="22" y2="12"/>
  <line x1="5" y1="5" x2="19" y2="19"/>
  <line x1="19" y1="5" x2="5" y2="19"/>
  <circle cx="12" cy="12" r="2.5" fill="{c0}"/>
</svg>'''
        },
        "reboot": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M3 12a9 9 0 0 1 15-6.7L21 8"/>
  <path d="M21 3v5h-5" stroke="{c4}"/>
  <path d="M21 12a9 9 0 0 1-15 6.7L3 16"/>
  <path d="M3 21v-5h5" stroke="{c4}"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M3 12a9 9 0 0 1 15-6.7L21 8"/>
  <path d="M21 3v5h-5"/>
  <path d="M21 12a9 9 0 0 1-15 6.7L3 16"/>
  <path d="M3 21v-5h5"/>
</svg>'''
        },
        "shutdown": {
            "normal": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M18.36 6.64a9 9 0 1 1-12.73 0"/>
  <line x1="12" y1="2" x2="12" y2="12" stroke="{c1}"/>
</svg>''',
            "hover": f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{c0}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M18.36 6.64a9 9 0 1 1-12.73 0"/>
  <line x1="12" y1="2" x2="12" y2="12"/>
</svg>'''
        }
    }

    # Save SVG icons
    for name, variants in svg_defs.items():
        norm_path = os.path.join(icons_dir, f"{name}.svg")
        hover_path = os.path.join(icons_dir, f"{name}-hover.svg")
        with open(norm_path, "w", encoding="utf-8") as f:
            f.write(variants["normal"] + "\n")
        with open(hover_path, "w", encoding="utf-8") as f:
            f.write(variants["hover"] + "\n")

    # Layout file
    layout_path = os.path.join(wlogout_dir, "layout")
    layout_content = """{
    "label" : "lock",
    "action" : "swaylock -f",
    "text" : "Lock",
    "keybind" : "l"
}
{
    "label" : "logout",
    "action" : "swaymsg exit",
    "text" : "Logout",
    "keybind" : "e"
}
{
    "label" : "suspend",
    "action" : "systemctl suspend",
    "text" : "Suspend",
    "keybind" : "u"
}
{
    "label" : "hibernate",
    "action" : "systemctl hibernate",
    "text" : "Hibernate",
    "keybind" : "h"
}
{
    "label" : "reboot",
    "action" : "systemctl reboot",
    "text" : "Reboot",
    "keybind" : "r"
}
{
    "label" : "shutdown",
    "action" : "systemctl poweroff",
    "text" : "Shutdown",
    "keybind" : "s"
}
"""
    with open(layout_path, "w", encoding="utf-8") as f:
        f.write(layout_content)

    # Style.css
    style_path = os.path.join(wlogout_dir, "style.css")
    style_content = f"""/* wlogout style generated by wal-wlogout */

* {{
    background-image: none;
    box-shadow: none;
}}

window {{
    background-color: rgba({c0_rgb[0]}, {c0_rgb[1]}, {c0_rgb[2]}, 0.82);
}}

button {{
    border-radius: 20px;
    border-style: solid;
    border-width: 2px;
    border-color: rgba({c4_rgb[0]}, {c4_rgb[1]}, {c4_rgb[2]}, 0.28);
    text-decoration-color: {fg};
    color: {fg};
    background-color: rgba({c0_rgb[0]}, {c0_rgb[1]}, {c0_rgb[2]}, 0.88);
    font-family: 'JetBrainsMono Nerd Font', 'FiraCode Nerd Font', 'monospace';
    font-size: 15px;
    font-weight: 600;
    background-repeat: no-repeat;
    background-position: center 38%;
    background-size: 26%;
    margin: 12px;
    transition: all 0.25s cubic-bezier(0.165, 0.84, 0.44, 1);
}}

button:focus,
button:active,
button:hover {{
    background-color: {c4};
    color: {c0};
    border-color: {c4};
    outline-style: none;
    box-shadow: 0 0 20px rgba({c4_rgb[0]}, {c4_rgb[1]}, {c4_rgb[2]}, 0.45);
}}

/* Individual button icons and hover variations */
#lock {{
    background-image: image(url("{icons_dir}/lock.svg"));
}}
#lock:focus, #lock:active, #lock:hover {{
    background-image: image(url("{icons_dir}/lock-hover.svg"));
}}

#logout {{
    background-image: image(url("{icons_dir}/logout.svg"));
}}
#logout:focus, #logout:active, #logout:hover {{
    background-image: image(url("{icons_dir}/logout-hover.svg"));
}}

#suspend {{
    background-image: image(url("{icons_dir}/suspend.svg"));
}}
#suspend:focus, #suspend:active, #suspend:hover {{
    background-image: image(url("{icons_dir}/suspend-hover.svg"));
}}

#hibernate {{
    background-image: image(url("{icons_dir}/hibernate.svg"));
}}
#hibernate:focus, #hibernate:active, #hibernate:hover {{
    background-image: image(url("{icons_dir}/hibernate-hover.svg"));
}}

#reboot {{
    background-image: image(url("{icons_dir}/reboot.svg"));
}}
#reboot:focus, #reboot:active, #reboot:hover {{
    background-image: image(url("{icons_dir}/reboot-hover.svg"));
}}

#shutdown {{
    background-image: image(url("{icons_dir}/shutdown.svg"));
}}
#shutdown:focus, #shutdown:active, #shutdown:hover {{
    background-color: {c1};
    border-color: {c1};
    background-image: image(url("{icons_dir}/shutdown-hover.svg"));
    box-shadow: 0 0 20px rgba({c1_rgb[0]}, {c1_rgb[1]}, {c1_rgb[2]}, 0.5);
}}
"""
    with open(style_path, "w", encoding="utf-8") as f:
        f.write(style_content)

    print("==> wlogout theme and icons successfully updated with Pywal colors!")

if __name__ == "__main__":
    main()
