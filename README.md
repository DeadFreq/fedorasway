# fedorasway

My own Fedora Sway look and feel

## Requirements

Make sure the following packages and tools used by these configurations and scripts are installed:

- `sway`, `swaybg`, `swaylock`
- `waybar`, `fuzzel`, `wlogout`
- `alacritty`, `fish`, `fastfetch`
- `pywal` (`wal`), `jq`, `python3`
- `grim`, `wl-clipboard` (`wl-copy`), `libnotify` (`notify-send`)
- `pcmanfm`, `pavucontrol`
- Fonts: `FiraCode Nerd Font` and `JetBrainsMono Nerd Font`

## Installation

```bash
git clone https://github.com/DeadFreq/fedorasway.git && \
cd fedorasway && \
mkdir -p ~/.config && cp -r ~/.config ~/.config.bak-$(date +%Y%m%d-%H%M%S) && \
mkdir -p ~/.local/bin ~/Pictures/Wallpapers && \
cp -r .config/. ~/.config/ && \
cp .local/bin/set-wallpaper ~/.local/bin/ && \
chmod +x ~/.local/bin/set-wallpaper ~/.config/wal/wal-set ~/.config/wal/wal-fuzzel.sh ~/.config/wal/wal-wlogout.sh ~/.config/wal/wal-wlogout.py ~/.config/waybar/scripts/layout.py && \
cp wallpapers/589392-artwork-death-LOcchio-Occidentale-Nicola-Samori.jpg ~/Pictures/Wallpapers/ && \
sed -i "s|/home/user|$HOME|g" ~/.config/alacritty/alacritty.toml ~/.config/fish/config.fish ~/.config/wlogout/style.css && \
~/.local/bin/set-wallpaper ~/Pictures/Wallpapers/589392-artwork-death-LOcchio-Occidentale-Nicola-Samori.jpg
```

This backs up `~/.config`, installs the configs, scripts, and wallpaper, updates `/home/user` references to `$HOME`, and applies the wallpaper and pywal colors. Run the final `set-wallpaper` step inside an active Sway session (or reload Sway afterwards with `Mod+Shift+c`).

### Optional: Disable sleep / idle

```bash
systemctl --user daemon-reload && systemctl --user enable --now nosleep.service
```

# Alacritty syncing with pywal

![Alacritty syncing with pywal](screenshots/alacritty-pywal.jpg)

# Look and feel

![Look and feel](screenshots/look-and-feel.jpg)
