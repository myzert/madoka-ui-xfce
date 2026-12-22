# madoka-ui-fxce

A clean, feminine, white-and-sakura-pink **Puella Magi Madoka Magica** (*Mahou Shoujo*) desktop environment setup for **XFCE4**, featuring **Kitty Terminal** with an inline Kaname Madoka PNG greeting, custom pink notifications, Wi-Fi & Bluetooth tray managers, **Thunar** with pink folders, and a one-command auto-installer.

---

## Previews

### Clean Desktop, Kitty Terminal (`madoka@mejika`) & Custom Pink Notification
![Desktop & Kitty Preview](screenshots/desktop-kitty.png)

### Thunar File Manager & Papirus Pink Folders
![Thunar & Notification Preview](screenshots/desktop-thunar.png)

---

## Features

- **Official Anime Kaname Madoka Wallpapers**: Clean white-and-pink anime artwork (`1920x1080`) for Workspace 1 and pastel yukata artwork for Workspace 2.
- **Kitty Terminal (`madoka@mejika`)**:
  - Soft sakura-pink canvas (`#FFF0F6`) with high-contrast berry-plum text (`#4A152E`).
  - Rounded pink powerline tabs, beam cursor with trail, and VNC/software-GL wrapper (`/usr/local/bin/kitty`).
  - Inline **Kaname Madoka PNG** (`fastfetch` via `kitty-icat`) paired with a `Konnichiwa` greeting on every new terminal window.
  - Proper Unicode symbol font fallback (`♡`, `♥`) via `symbol_map` and `fontconfig`.
- **Cohesive White-Pink GTK3/GTK4 & Window Manager**:
  - `Colloid-Pink-Light` GTK theme + custom `Madoka-Pink-XFWM` light sakura-pink window titlebars.
  - `Papirus` icon theme with pink folders (`papirus-folders -C pink`).
  - `Quicksand` UI font + `JetBrains Mono` terminal font.
  - Custom CSS styling for Whisker Menu, Thunar (sidebar, toolbar, infobar), Clock Calendar popover, context menus, tooltips, scrollbars, and switches.
- **Top Bar, Dock & System Utilities**:
  - Love Pink menu icon (`/usr/share/pixmaps/madoka-love-pink.svg`) with `♡ Madoka` Whisker Menu (favorites, lock, logout, restart, shutdown).
  - Workspace Switcher (`pager`), Clipboard Manager (`xfce4-clipman-plugin`), Pink CPU/Net monitors, and `♡ ... ♥` Clock.
  - **Wi-Fi / Network Manager UI** (`network-manager-gnome` / `nm-applet`), **Bluetooth Manager UI** (`blueman`), and **Audio Control** (`xfce4-pulseaudio-plugin` + `pavucontrol`).
  - **Plank Bottom Dock** with custom `Madoka-Pink` theme.
  - Clean desktop (desktop clutter icons hidden, no Conky overlay).
- **Custom Pink Notifications (`xfce4-notifyd`)**:
  - Translucent sakura-pink notification popups with pink border, rounded corners, rose summary text, and pink progress bars.

---

## Quick Auto-Install

Tested on **Ubuntu 24.04 / 26.04** and Debian-based XFCE4 systems:

```bash
git clone https://github.com/myzert/madoka-ui-fxce.git
cd madoka-ui-fxce
bash install.sh
```

> **Note:** On VNC/noVNC sessions, `install.sh` automatically configures `/usr/local/bin/kitty` with `LIBGL_ALWAYS_SOFTWARE=1` and sets `GTK_THEME=Colloid-Pink-Light` in the live D-Bus session so all applications launch in light pink immediately.

---

## Repository Structure

```text
madoka-ui-fxce/
├── install.sh                       # One-command auto-installer
├── README.md                        # Documentation (this file)
├── screenshots/                     # Live desktop previews
│   ├── desktop-kitty.png
│   └── desktop-thunar.png
├── assets/
│   ├── icons/
│   │   ├── madoka-love-pink.svg     # Pink heart menu icon
│   │   ├── madoka-soul-gem.svg      # Soul Gem icon
│   │   └── madoka-terminal.png      # Cropped Madoka PNG for Kitty fastfetch
│   └── wallpapers/
│       ├── madoka-anime-white-pink.jpg
│       ├── madoka-yukata-pastel.jpg
│       └── madoka-sakura.jpg
└── configs/
    ├── fastfetch/config.jsonc       # kitty-icat PNG & pink fastfetch theme
    ├── fontconfig/local.conf        # Unicode symbol fallback
    ├── gtk-3.0/
    │   ├── gtk.css                  # Panel, Whisker, Thunar, Calendar, Notifyd CSS
    │   └── settings.ini
    ├── gtk-4.0/settings.ini
    ├── kitty/kitty.conf             # Sakura-pink Kitty config
    ├── plank/Madoka-Pink/dock.theme # Custom Plank dock theme
    ├── xfce4/helpers.rc             # Default Kitty & Thunar helpers
    └── xfwm4/Madoka-Pink-XFWM/      # Custom light sakura-pink window titlebars
```

---

## Kitty Shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + Shift + T` | Open new pink powerline tab |
| `Ctrl + Shift + Enter` | Open new split / window |
| `Ctrl + Shift + W` | Close current window |
| `Ctrl + Shift + F` | Search scrollback history |

## New Features Added
- **Zsh + Starship + Auto-Correct & Auto-Complete**:
  - `zsh`, `zsh-autosuggestions`, `zsh-syntax-highlighting`, `fzf`, `starship`, and `thefuck` (`fuck` / `fk`) configured in `configs/zsh/.zshrc` and `configs/starship/starship.toml`.
- **Mahou Shoujo Material 3 Theme & Wallpaper Panel** (`mahou-theme-panel`):
  - Material 3 dynamic-color GTK3 GUI with Soul Gem SVG icons (`mahou-panel/`).
  - Switch between 6 Mahou Shoujo themes (Madoka, Homura, Sayaka, Mami, Kyoko, Nagisa) for XFCE panel/menu, Thunar, Terminal, Starship prompt, and wallpapers (including custom file picker & clean desktop without desktop icon clutter).
- **Madoka-Magica Animated X11 Cursor Theme**:
  - Converted from `madoka-magica.zip` into `assets/cursors/Madoka-Magica/` and activated via `xsettings`.

## License
This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)** — see the [LICENSE](LICENSE) file for details.
