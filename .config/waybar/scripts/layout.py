#!/usr/bin/env python3
import json
import subprocess
import sys

def get_status(layout_name):
    if "Arabic" in layout_name or "ara" in layout_name.lower():
        return {"text": " AR", "tooltip": "Language: Arabic (AR)", "class": "ar"}
    else:
        return {"text": " US", "tooltip": "Language: English (US)", "class": "us"}

def fetch_current_layout():
    try:
        inputs = json.loads(subprocess.check_output(["swaymsg", "-t", "get_inputs"]))
        for inp in inputs:
            if inp.get("type") == "keyboard" and inp.get("xkb_active_layout_name"):
                return inp["xkb_active_layout_name"]
    except Exception:
        pass
    return "English (US)"

# Emit current status on startup
print(json.dumps(get_status(fetch_current_layout())), flush=True)

# Subscribe to Sway input events for instant real-time updates
try:
    proc = subprocess.Popen(["swaymsg", "-t", "subscribe", "-m", "[\"input\"]"], stdout=subprocess.PIPE, text=True)
    for line in proc.stdout:
        try:
            ev = json.loads(line)
            if ev.get("change") == "xkb_layout":
                inp = ev.get("input", {})
                name = inp.get("xkb_active_layout_name", "")
                if name:
                    print(json.dumps(get_status(name)), flush=True)
        except Exception:
            pass
except Exception:
    sys.exit(1)
