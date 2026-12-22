#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_USER="${SUDO_USER:-$USER}"
TARGET_HOME="$(eval echo "~$TARGET_USER")"
CONFIG_DIR="$TARGET_HOME/.config"

echo "♡ Installing Madoka UI XFCE for $TARGET_USER..."

if command -v apt-get >/dev/null 2>&1; then
  export DEBIAN_FRONTEND=noninteractive
  sudo apt-get update -qq
  sudo apt-get install -y -qq \
    xfce4 xfce4-goodies xfce4-whiskermenu-plugin xfce4-clipman-plugin \
    xfce4-pulseaudio-plugin pavucontrol network-manager-gnome blueman libnotify-bin \
    kitty plank fastfetch thunar \
    papirus-icon-theme arc-theme sassc gtk2-engines-murrine gtk2-engines-pixbuf \
    libglib2.0-dev-bin fonts-quicksand fonts-jetbrains-mono fonts-dejavu-core fonts-noto-color-emoji \
    zsh zsh-autosuggestions zsh-syntax-highlighting thefuck fzf starship \
    python3-gi python3-cairo python3-pil \
    git curl >/dev/null
fi

# 1. Install Colloid-Pink GTK theme
if [ ! -d /usr/share/themes/Colloid-Pink-Light ]; then
  rm -rf /tmp/Colloid-gtk-theme
  git clone --depth=1 https://github.com/vinceliuice/Colloid-gtk-theme.git /tmp/Colloid-gtk-theme
  sudo /tmp/Colloid-gtk-theme/install.sh -t pink -c light -d /usr/share/themes || true
  sudo /tmp/Colloid-gtk-theme/install.sh -t pink -c dark -d /usr/share/themes || true
  rm -rf /tmp/Colloid-gtk-theme
fi

# 2. Papirus Pink Folders
if [ ! -x /usr/local/bin/papirus-folders ]; then
  sudo curl -sL "https://raw.githubusercontent.com/PapirusDevelopmentTeam/papirus-folders/master/papirus-folders" -o /usr/local/bin/papirus-folders
  sudo chmod +x /usr/local/bin/papirus-folders
fi
sudo /usr/local/bin/papirus-folders -C pink --theme Papirus || true

# 3. Wallpapers, Icons, Madoka-Pink-XFWM, Plank Theme & Fontconfig
sudo mkdir -p /usr/share/backgrounds/madoka /usr/share/plank/themes/Madoka-Pink /usr/share/pixmaps /usr/share/themes /usr/share/icons /etc/fonts
sudo cp -r "$SCRIPT_DIR/assets/wallpapers/"* /usr/share/backgrounds/madoka/
sudo cp "$SCRIPT_DIR/assets/icons/"* /usr/share/pixmaps/
sudo rm -rf /usr/share/icons/Madoka-Magica
sudo cp -a "$SCRIPT_DIR/assets/cursors/Madoka-Magica" /usr/share/icons/Madoka-Magica
sudo cp -r "$SCRIPT_DIR/configs/xfwm4/Madoka-Pink-XFWM" /usr/share/themes/
sudo cp "$SCRIPT_DIR/configs/plank/Madoka-Pink/dock.theme" /usr/share/plank/themes/Madoka-Pink/
sudo cp "$SCRIPT_DIR/configs/fontconfig/local.conf" /etc/fonts/local.conf
sudo fc-cache -f >/dev/null 2>&1 || true

# 4. Kitty wrapper for VNC/software OpenGL compatibility
sudo tee /usr/local/bin/kitty >/dev/null << "KWRAP"
#!/bin/sh
export LIBGL_ALWAYS_SOFTWARE=1
exec /usr/bin/kitty "$@"
KWRAP
sudo chmod +x /usr/local/bin/kitty
if [ -f /usr/share/applications/kitty.desktop ]; then
  sudo sed -i "s|^Exec=kitty|Exec=/usr/local/bin/kitty|" /usr/share/applications/kitty.desktop
fi

# 5. User Configs
mkdir -p "$CONFIG_DIR"/{kitty,gtk-3.0,gtk-4.0,fastfetch,xfce4,plank/dock1/launchers}
cp "$SCRIPT_DIR/configs/kitty/kitty.conf" "$CONFIG_DIR/kitty/"
cp "$SCRIPT_DIR/configs/gtk-3.0/gtk.css" "$CONFIG_DIR/gtk-3.0/"
cp "$SCRIPT_DIR/configs/gtk-3.0/settings.ini" "$CONFIG_DIR/gtk-3.0/"
cp "$SCRIPT_DIR/configs/gtk-4.0/settings.ini" "$CONFIG_DIR/gtk-4.0/"
cp "$SCRIPT_DIR/configs/fastfetch/config.jsonc" "$CONFIG_DIR/fastfetch/"
cp "$SCRIPT_DIR/configs/xfce4/helpers.rc" "$CONFIG_DIR/xfce4/"
cp "$SCRIPT_DIR/configs/zsh/.zshrc" "$TARGET_HOME/.zshrc"
cp "$SCRIPT_DIR/configs/starship/starship.toml" "$CONFIG_DIR/starship.toml"

# 5b. Mahou Shoujo Material 3 Theme & Wallpaper Panel + Cursors
mkdir -p "$TARGET_HOME/.local/bin" "$TARGET_HOME/.local/share/mahou-themes/icons" "$TARGET_HOME/.local/share/mahou-themes/wallpapers" "$TARGET_HOME/.icons/default"
cp "$SCRIPT_DIR/mahou-panel/mahou-theme-panel" "$TARGET_HOME/.local/bin/mahou-theme-panel"
cp "$SCRIPT_DIR/mahou-panel/mahou-audio-panel" "$TARGET_HOME/.local/bin/mahou-audio-panel"
chmod +x "$TARGET_HOME/.local/bin/mahou-theme-panel" "$TARGET_HOME/.local/bin/mahou-audio-panel"
cp "$SCRIPT_DIR/mahou-panel/"*.py "$TARGET_HOME/.local/share/mahou-themes/"
cp "$SCRIPT_DIR/mahou-panel/icons/"*.svg "$TARGET_HOME/.local/share/mahou-themes/icons/"
cp "$SCRIPT_DIR/assets/wallpapers/mahou/"*.png "$TARGET_HOME/.local/share/mahou-themes/wallpapers/"
sudo cp "$SCRIPT_DIR/mahou-panel/mahou-theme-panel.desktop" /usr/local/share/applications/mahou-theme-panel.desktop
sudo cp "$SCRIPT_DIR/mahou-panel/mahou-audio-panel.desktop" /usr/local/share/applications/mahou-audio-panel.desktop
sudo cp "$SCRIPT_DIR/mahou-panel/mahou-audio-init" /usr/local/bin/mahou-audio-init
sudo chmod +x /usr/local/bin/mahou-audio-init
sudo cp "$SCRIPT_DIR/mahou-panel/mahou-audio.sh" /etc/profile.d/mahou-audio.sh
mkdir -p "$CONFIG_DIR/autostart"
cp "$SCRIPT_DIR/mahou-panel/mahou-pulseaudio.desktop" "$CONFIG_DIR/autostart/mahou-pulseaudio.desktop"
/usr/local/bin/mahou-audio-init || true
printf '[Icon Theme]\nInherits=Madoka-Magica\n' > "$TARGET_HOME/.icons/default/index.theme"
ln -sfn /usr/share/icons/Madoka-Magica "$TARGET_HOME/.icons/Madoka-Magica"
if command -v zsh >/dev/null 2>&1; then
  sudo chsh -s "$(command -v zsh)" "$TARGET_USER" || true
fi

cat > "$CONFIG_DIR/plank/dock1/launchers/kitty.dockitem" << "DITEM"
[PlankDockItemPreferences]
Launcher=file:///usr/share/applications/kitty.desktop
DITEM

# 6. Bash prompt madoka@mejika + Konnichiwa fastfetch
sed -i "/# MADOKA_PINK_PROMPT/,+15d" "$TARGET_HOME/.bashrc" 2>/dev/null || true
cat >> "$TARGET_HOME/.bashrc" << "BPROMPT"

# MADOKA_PINK_PROMPT
PROMPT_COMMAND="printf \"\033]0;madoka@mejika\007\""
PS1="\[\e[38;5;212m\]♡ \[\e[38;5;205m\]madoka@mejika \[\e[38;5;218m\]\w \[\e[38;5;212m\]♥ \[\e[0m\]"
if [[ $- == *i* ]] && [ -n "${KITTY_WINDOW_ID:-}" ] && [ -z "${MADOKA_GREETED:-}" ]; then
  export MADOKA_GREETED=1
  fastfetch
  echo -e "\e[1;38;5;205m  ♡ Konnichiwa, madoka@mejika! Selamat datang di Mahou Shoujo Terminal~ ♥\e[0m"
fi
BPROMPT

# 7. Apply live XFCE settings if display session is active
if [ -n "${DISPLAY:-}" ] || pgrep -x xfce4-session >/dev/null 2>&1; then
  export DISPLAY="${DISPLAY:-:1}"
  if [ -z "${DBUS_SESSION_BUS_ADDRESS:-}" ] && pgrep -x xfce4-session >/dev/null 2>&1; then
    DBUS_ADDR=$(tr "\0" "\n" < /proc/$(pgrep -n xfce4-session)/environ | grep ^DBUS_SESSION_BUS_ADDRESS= | cut -d= -f2-)
    export DBUS_SESSION_BUS_ADDRESS="$DBUS_ADDR"
  fi

  dbus-update-activation-environment --all GTK_THEME=Colloid-Pink-Light 2>/dev/null || true
  xfconf-query -c xsettings -p /Net/ThemeName -n -t string -s "Colloid-Pink-Light"
  xfconf-query -c xsettings -p /Net/IconThemeName -n -t string -s "Papirus"
  xfconf-query -c xsettings -p /Gtk/CursorThemeName -n -t string -s "Madoka-Magica"
  xfconf-query -c xsettings -p /Gtk/FontName -n -t string -s "Quicksand Medium 10"
  xfconf-query -c xfwm4 -p /general/theme -n -t string -s "Madoka-Pink-XFWM"
  xfconf-query -c xfwm4 -p /general/title_font -n -t string -s "Quicksand Bold 10"
  xfconf-query -c xfwm4 -p /general/title_alignment -n -t string -s "center"
  xfconf-query -c xfce4-panel -p /plugins/plugin-1/button-icon -n -t string -s "/usr/share/pixmaps/madoka-love-pink.svg" || true
  xfconf-query -c xfce4-panel -p /plugins/plugin-4/mixer-command -n -t string -s "$TARGET_HOME/.local/bin/mahou-audio-panel" || true

  # Custom Pink Notifications
  xfconf-query -c xfce4-notifyd -p /theme -n -t string -s "Colloid-Pink-Light"
  xfconf-query -c xfce4-notifyd -p /notify-location -n -t uint -s 2
  xfconf-query -c xfce4-notifyd -p /expire-timeout -n -t int -s 5
  xfconf-query -c xfce4-notifyd -p /initial-opacity -n -t double -s 0.96
  xfconf-query -c xfce4-notifyd -p /do-fadeout -n -t bool -s true

  # Clean desktop
  xfconf-query -c xfce4-desktop -p /desktop-icons/file-icons/show-home -n -t bool -s false
  xfconf-query -c xfce4-desktop -p /desktop-icons/file-icons/show-trash -n -t bool -s false
  xfconf-query -c xfce4-desktop -p /desktop-icons/file-icons/show-filesystem -n -t bool -s false
  xfconf-query -c xfce4-desktop -p /desktop-icons/file-icons/show-removable -n -t bool -s false

  for prop in $(xfconf-query -c xfce4-desktop -l | grep "last-image$"); do
    if echo "$prop" | grep -q "workspace1"; then
      xfconf-query -c xfce4-desktop -p "$prop" -s "/usr/share/backgrounds/madoka/madoka-yukata-pastel.jpg"
    else
      xfconf-query -c xfce4-desktop -p "$prop" -s "/usr/share/backgrounds/madoka/madoka-anime-white-pink.jpg"
    fi
  done

  # Thunar clean settings
  xfconf-query -c thunar -p /default-view -n -t string -s "ThunarIconView"
  xfconf-query -c thunar -p /last-show-hidden -n -t bool -s false
  xfconf-query -c thunar -p /last-side-pane -n -t string -s "ThunarShortcutsPane"
  xfconf-query -c thunar -p /last-statusbar-visible -n -t bool -s true

  gsettings set net.launchpad.plank.dock.settings:/net/launchpad/plank/docks/dock1/ theme "Madoka-Pink" || true
  GTK_THEME=Colloid-Pink-Light xfce4-panel -r >/dev/null 2>&1 || true
  xfdesktop --reload >/dev/null 2>&1 || true
fi

echo "♡ Madoka UI XFCE installation complete! ♥"
