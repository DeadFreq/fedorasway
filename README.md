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

1. Clone the repository:

```bash
git clone https://github.com/DeadFreq/fedorasway.git && cd fedorasway
```

2. *(Optional)* Back up your existing `~/.config` directory before replacing any files:

```bash
cp -r ~/.config ~/.config.bak
```

3. Copy the configuration files into `~/.config/`:

```bash
mkdir -p ~/.config && cp -r .config/* ~/.config/
```

4. Copy the wallpaper script to `~/.local/bin/` and make sure all scripts are executable:

```bash
mkdir -p ~/.local/bin && cp .local/bin/set-wallpaper ~/.local/bin/ && chmod +x ~/.local/bin/set-wallpaper ~/.config/wal/wal-set ~/.config/wal/wal-fuzzel.sh ~/.config/wal/wal-wlogout.sh ~/.config/wal/wal-wlogout.py ~/.config/waybar/scripts/layout.py
```

5. Copy the wallpaper into `~/Pictures/Wallpapers/`:

```bash
mkdir -p ~/Pictures/Wallpapers && cp wallpapers/589392-artwork-death-LOcchio-Occidentale-Nicola-Samori.jpg ~/Pictures/Wallpapers/
```

6. Reload the systemd user daemon and enable `nosleep.service` (prevents screen sleep, idle, and suspend):

```bash
systemctl --user daemon-reload && systemctl --user enable --now nosleep.service
```

7. If your Linux username is not `user`, replace `/home/user` with your own home directory in the config files that reference it (`.config/alacritty/alacritty.toml`, `.config/fish/config.fish`, and `.config/wlogout/style.css`):

```bash
sed -i "s|/home/user|$HOME|g" ~/.config/alacritty/alacritty.toml ~/.config/fish/config.fish ~/.config/wlogout/style.css
```

8. Apply the wallpaper, generate the pywal color scheme across Sway, Waybar, Alacritty, Fuzzel, and wlogout, and reload Sway:

```bash
~/.local/bin/set-wallpaper ~/Pictures/Wallpapers/589392-artwork-death-LOcchio-Occidentale-Nicola-Samori.jpg
```

*(If needed, you can also reload Sway manually with `swaymsg reload` or `Mod+Shift+c`.)*

# Alacritty syncing with pywal

![Alacritty syncing with pywal](screenshots/alacritty-pywal.jpg)

# Look and feel

![Look and feel](screenshots/look-and-feel.jpg)
