"""Mahou Shoujo Theme Definitions and System Applier for XFCE4 + Terminal + Starship."""

import os
import subprocess
from pathlib import Path

WALLPAPER_DIR = Path("/root/.local/share/mahou-themes/wallpapers")
GTK_CSS_PATH = Path("/root/.config/gtk-3.0/gtk.css")
STARSHIP_PATH = Path("/root/.config/starship.toml")

THEMES = {
    "madoka": {
        "id": "madoka",
        "name": "Kaname Madoka",
        "title": "Sakura Pink",
        "quote": "Don't forget. Always, somewhere, someone is fighting for you.",
        "is_dark": False,
        "accent": "#FF69B4",
        "accent_hover": "#FF85B8",
        "accent_deep": "#D81B60",
        "border": "#FF9EC7",
        "border_soft": "#FFB3D1",
        "bg_main": "#FFF7FA",
        "bg_alt": "#FFEBF3",
        "bg_soft": "#FFF0F6",
        "bg_card": "#FFFBFD",
        "bg_panel": "rgba(255, 242, 248, 0.95)",
        "bg_notify": "rgba(255, 245, 249, 0.96)",
        "text": "#5C2340",
        "text_hover": "#4A152E",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#591B3A",
        "term_bg": "#FFEBF3",
        "term_cursor": "#FF4081",
        "term_sel_bg": "#FF69B4",
        "term_bold": "#C2185B",
        "term_palette": "#591B3A;#E91E63;#D81B60;#C2185B;#FF4081;#AB47BC;#EC407A;#880E4F;#8E4A68;#FF5C93;#F06292;#E91E63;#FF69B4;#BA68C8;#FF80AB;#FFF5F9",
        "starship_user": "bold #FF4081",
        "starship_host": "bold #AB47BC",
        "starship_dir": "bold #D81B60",
        "starship_git": "bold #EC407A",
        "starship_ok": "bold #FF69B4",
        "wp_grad": ("#FFE4F0", "#FFB3D1", "#FF69B4"),
        "default_wallpaper": "/root/madoka-ui-fxce/assets/wallpapers/madoka-sakura.jpg",
    },
    "homura": {
        "id": "homura",
        "name": "Akemi Homura",
        "title": "Midnight Violet",
        "quote": "I will keep repeating it, no matter how many times it takes.",
        "is_dark": True,
        "accent": "#A855F7",
        "accent_hover": "#C084FC",
        "accent_deep": "#7E22CE",
        "border": "#9333EA",
        "border_soft": "#6B21A8",
        "bg_main": "#171123",
        "bg_alt": "#211833",
        "bg_soft": "#2A1F40",
        "bg_card": "#1D152B",
        "bg_panel": "rgba(23, 17, 35, 0.95)",
        "bg_notify": "rgba(29, 21, 43, 0.96)",
        "text": "#F3E8FF",
        "text_hover": "#FFFFFF",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#F3E8FF",
        "term_bg": "#150F21",
        "term_cursor": "#C084FC",
        "term_sel_bg": "#9333EA",
        "term_bold": "#D8B4FE",
        "term_palette": "#1E162E;#F43F5E;#34D399;#FBBF24;#A855F7;#C084FC;#38BDF8;#E9D5FF;#6D598A;#FB7185;#6EE7B7;#FDE047;#C084FC;#D8B4FE;#7DD3FC;#FAF5FF",
        "starship_user": "bold #C084FC",
        "starship_host": "bold #F472B6",
        "starship_dir": "bold #A855F7",
        "starship_git": "bold #38BDF8",
        "starship_ok": "bold #C084FC",
        "wp_grad": ("#0F0A1A", "#2E1065", "#9333EA"),
        "default_wallpaper": str(WALLPAPER_DIR / "homura.png"),
    },
    "sayaka": {
        "id": "sayaka",
        "name": "Miki Sayaka",
        "title": "Azure Symphony",
        "quote": "I'll protect what's important to me, with all my strength!",
        "is_dark": False,
        "accent": "#0EA5E9",
        "accent_hover": "#38BDF8",
        "accent_deep": "#0284C7",
        "border": "#7DD3FC",
        "border_soft": "#BAE6FD",
        "bg_main": "#F0F9FF",
        "bg_alt": "#E0F2FE",
        "bg_soft": "#ECF8FF",
        "bg_card": "#F8FCFF",
        "bg_panel": "rgba(240, 249, 255, 0.95)",
        "bg_notify": "rgba(240, 249, 255, 0.96)",
        "text": "#0C4A6E",
        "text_hover": "#082F49",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#0C4A6E",
        "term_bg": "#E8F6FF",
        "term_cursor": "#0284C7",
        "term_sel_bg": "#38BDF8",
        "term_bold": "#0369A1",
        "term_palette": "#0C4A6E;#E11D48;#059669;#D97706;#0284C7;#6366F1;#0891B2;#075985;#477C9E;#F43F5E;#10B981;#F59E0B;#38BDF8;#818CF8;#22D3EE;#F0F9FF",
        "starship_user": "bold #0284C7",
        "starship_host": "bold #6366F1",
        "starship_dir": "bold #0EA5E9",
        "starship_git": "bold #0891B2",
        "starship_ok": "bold #0EA5E9",
        "wp_grad": ("#E0F2FE", "#7DD3FC", "#0284C7"),
        "default_wallpaper": str(WALLPAPER_DIR / "sayaka.png"),
    },
    "mami": {
        "id": "mami",
        "name": "Tomoe Mami",
        "title": "Golden Ribbon",
        "quote": "You don't have to worry anymore. Everything will be fine.",
        "is_dark": False,
        "accent": "#F59E0B",
        "accent_hover": "#FBBF24",
        "accent_deep": "#D97706",
        "border": "#FCD34D",
        "border_soft": "#FDE68A",
        "bg_main": "#FFFBEB",
        "bg_alt": "#FEF3C7",
        "bg_soft": "#FFF7D6",
        "bg_card": "#FFFCF2",
        "bg_panel": "rgba(255, 251, 235, 0.95)",
        "bg_notify": "rgba(255, 251, 235, 0.96)",
        "text": "#78350F",
        "text_hover": "#451A03",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#78350F",
        "term_bg": "#FFF6D6",
        "term_cursor": "#D97706",
        "term_sel_bg": "#F59E0B",
        "term_bold": "#B45309",
        "term_palette": "#78350F;#DC2626;#15803D;#D97706;#B45309;#9333EA;#0D9488;#92400E;#A16207;#EF4444;#16A34A;#F59E0B;#FBBF24;#A855F7;#14B8A6;#FFFBEB",
        "starship_user": "bold #D97706",
        "starship_host": "bold #B45309",
        "starship_dir": "bold #F59E0B",
        "starship_git": "bold #EA580C",
        "starship_ok": "bold #F59E0B",
        "wp_grad": ("#FFFBEB", "#FDE68A", "#F59E0B"),
        "default_wallpaper": str(WALLPAPER_DIR / "mami.png"),
    },
    "kyoko": {
        "id": "kyoko",
        "name": "Sakura Kyoko",
        "title": "Crimson Apple",
        "quote": "Don't waste food, and don't waste a wish you fought for.",
        "is_dark": False,
        "accent": "#EF4444",
        "accent_hover": "#F87171",
        "accent_deep": "#DC2626",
        "border": "#FCA5A5",
        "border_soft": "#FECACA",
        "bg_main": "#FFF5F5",
        "bg_alt": "#FEE2E2",
        "bg_soft": "#FFEBEB",
        "bg_card": "#FFF9F9",
        "bg_panel": "rgba(255, 245, 245, 0.95)",
        "bg_notify": "rgba(255, 245, 245, 0.96)",
        "text": "#7F1D1D",
        "text_hover": "#450A0A",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#7F1D1D",
        "term_bg": "#FFEBEB",
        "term_cursor": "#DC2626",
        "term_sel_bg": "#EF4444",
        "term_bold": "#B91C1C",
        "term_palette": "#7F1D1D;#DC2626;#15803D;#EA580C;#B91C1C;#9333EA;#E11D48;#991B1B;#B91C1C;#EF4444;#22C55E;#F97316;#F87171;#C084FC;#FB7185;#FFF5F5",
        "starship_user": "bold #DC2626",
        "starship_host": "bold #EA580C",
        "starship_dir": "bold #EF4444",
        "starship_git": "bold #E11D48",
        "starship_ok": "bold #EF4444",
        "wp_grad": ("#FFF1F2", "#FDA4AF", "#E11D48"),
        "default_wallpaper": str(WALLPAPER_DIR / "kyoko.png"),
    },
    "nagisa": {
        "id": "nagisa",
        "name": "Momoe Nagisa",
        "title": "Mint & Berry",
        "quote": "Cheese! Let's make everything sweet and colorful!",
        "is_dark": False,
        "accent": "#EC4899",
        "accent_hover": "#F472B6",
        "accent_deep": "#059669",
        "border": "#6EE7B7",
        "border_soft": "#A7F3D0",
        "bg_main": "#F3FAF7",
        "bg_alt": "#E6F7F0",
        "bg_soft": "#FCE7F3",
        "bg_card": "#F8FCFA",
        "bg_panel": "rgba(243, 250, 247, 0.95)",
        "bg_notify": "rgba(243, 250, 247, 0.96)",
        "text": "#3B1D36",
        "text_hover": "#1F0D1C",
        "text_on_accent": "#FFFFFF",
        "term_fg": "#3B1D36",
        "term_bg": "#EEFBF5",
        "term_cursor": "#EC4899",
        "term_sel_bg": "#EC4899",
        "term_bold": "#059669",
        "term_palette": "#3B1D36;#EC4899;#10B981;#F59E0B;#06B6D4;#A855F7;#F43F5E;#5B2D54;#6B4265;#F472B6;#34D399;#FBBF24;#22D3EE;#C084FC;#FB7185;#F3FAF7",
        "starship_user": "bold #EC4899",
        "starship_host": "bold #10B981",
        "starship_dir": "bold #059669",
        "starship_git": "bold #F43F5E",
        "starship_ok": "bold #10B981",
        "wp_grad": ("#ECFDF5", "#A7F3D0", "#F472B6"),
        "default_wallpaper": str(WALLPAPER_DIR / "nagisa.png"),
    },
}


def render_gtk_css(t: dict) -> str:
    return f"""/* === Mahou Shoujo Theme: {t['name']} ({t['title']}) === */
.xfce4-panel {{
  background-color: {t['bg_panel']};
  border-bottom: 2px solid {t['border']};
  border-radius: 0px 0px 18px 18px;
  color: {t['text']};
  font-weight: 600;
  padding: 2px 8px;
}}
.xfce4-panel button {{
  color: {t['text']};
  background-color: {t['bg_alt']};
  border: 1px solid {t['border_soft']};
  border-radius: 999px;
  margin: 4px 3px;
  padding: 2px 11px;
  transition: all 150ms ease;
}}
.xfce4-panel button:hover {{
  background-color: {t['accent_hover']};
  border-color: {t['accent']};
  color: {t['text_on_accent']};
}}
.xfce4-panel button:checked {{
  background-color: {t['accent']};
  border: 1px solid {t['accent_deep']};
  color: {t['text_on_accent']};
}}

/* Whisker Menu Pill */
.xfce4-panel #whiskermenu-button {{
  background-color: {t['accent']};
  border: 1px solid {t['accent_deep']};
  color: {t['text_on_accent']};
  border-radius: 999px;
  padding: 3px 14px;
  margin: 4px 6px 4px 2px;
  font-weight: bold;
}}
.xfce4-panel #whiskermenu-button:hover {{
  background-color: {t['accent_hover']};
}}

/* Clock Pill Chip */
.xfce4-panel #clock-button {{
  background-color: {t['bg_card']};
  border: 1.5px solid {t['accent']};
  color: {t['text']};
  border-radius: 999px;
  padding: 3px 14px;
  margin: 4px 2px 4px 4px;
  font-weight: bold;
}}
.xfce4-panel #clock-button:hover {{
  background-color: {t['accent']};
  color: {t['text_on_accent']};
}}

/* Systray / Wi-Fi / Bluetooth Capsule */
.xfce4-panel #systray-6,
.xfce4-panel #sn-box {{
  background-color: {t['bg_alt']};
  border: 1px solid {t['border_soft']};
  border-radius: 999px;
  padding: 2px 10px;
  margin: 4px 3px;
}}
.xfce4-panel #systray-6 button,
.xfce4-panel #sn-box button {{
  background-color: transparent;
  border: none;
  margin: 0px 2px;
  padding: 2px 5px;
}}
.xfce4-panel #systray-6 button:hover,
.xfce4-panel #sn-box button:hover {{
  background-color: {t['accent_hover']};
  border-radius: 999px;
}}

/* Workspace Pager Pill */
.xfce4-panel #pager-8 {{
  background-color: {t['bg_alt']};
  border: 1px solid {t['border_soft']};
  border-radius: 999px;
  padding: 2px 8px;
  margin: 4px 4px;
}}

/* === Whisker Menu === */
#whiskermenu-window {{
  background-color: {t['bg_main']};
  color: {t['text']};
  border: 2px solid {t['border']};
  border-radius: 16px;
}}
#whiskermenu-window * {{
  color: {t['text']};
}}
#whiskermenu-window entry {{
  background-color: {t['bg_card']};
  color: {t['text']};
  border: 1.5px solid {t['border_soft']};
  border-radius: 12px;
  padding: 6px 10px;
}}
#whiskermenu-window treeview,
#whiskermenu-window iconview {{
  background-color: {t['bg_card']};
  color: {t['text']};
}}
#whiskermenu-window treeview:selected,
#whiskermenu-window iconview:selected,
#whiskermenu-window button:checked,
#whiskermenu-window button:hover {{
  background-color: {t['accent_hover']};
  color: {t['text_on_accent']};
  border-radius: 10px;
}}

/* === Menus, Popovers, Tooltips === */
menu, .menu, .context-menu {{
  background-color: {t['bg_main']};
  color: {t['text']};
  border: 1.5px solid {t['border_soft']};
  border-radius: 12px;
  padding: 4px;
}}
menuitem {{
  border-radius: 8px;
  padding: 5px 10px;
  color: {t['text']};
}}
menuitem:hover {{
  background-color: {t['accent_hover']};
  color: {t['text_on_accent']};
}}
popover, popover.background {{
  background-color: {t['bg_main']};
  color: {t['text']};
  border: 1.5px solid {t['border']};
  border-radius: 14px;
}}
tooltip, tooltip.background {{
  background-color: {t['bg_soft']};
  color: {t['text']};
  border: 1px solid {t['border']};
  border-radius: 8px;
}}

/* === Clock Calendar Popup === */
calendar {{
  background-color: {t['bg_card']};
  color: {t['text']};
  border: 1px solid {t['border_soft']};
  border-radius: 10px;
  padding: 6px;
}}
calendar.header {{
  background-color: {t['bg_alt']};
  color: {t['text']};
  border-bottom: 1px solid {t['border_soft']};
}}
calendar:selected {{
  background-color: {t['accent']};
  color: {t['text_on_accent']};
  border-radius: 99px;
}}

/* === Thunar File Manager === */
.thunar, .thunar window {{
  background-color: {t['bg_main']};
  color: {t['text']};
}}
.thunar menubar, .thunar toolbar {{
  background-color: {t['bg_alt']};
  color: {t['text']};
  border-bottom: 1px solid {t['border_soft']};
}}
.thunar .sidebar, .thunar .sidebar treeview {{
  background-color: {t['bg_soft']};
  color: {t['text']};
}}
.thunar .standard-view, .thunar iconview, .thunar treeview {{
  background-color: {t['bg_card']};
  color: {t['text']};
}}
.thunar infobar.warning, .thunar infobar {{
  background-color: {t['bg_alt']};
  color: {t['text']};
  border-bottom: 1px solid {t['border']};
}}

/* === Global Window, Selection, Scrollbar, Widgets === */
headerbar, .titlebar {{
  background-color: {t['bg_alt']};
  color: {t['text']};
  border-bottom: 1px solid {t['border_soft']};
}}
selection, *:selected {{
  background-color: {t['accent_hover']};
  color: {t['text_on_accent']};
}}
scrollbar slider {{
  background-color: {t['border_soft']};
  border-radius: 99px;
}}
scrollbar slider:hover {{
  background-color: {t['accent']};
}}
switch:checked {{
  background-color: {t['accent']};
}}
check:checked, radio:checked {{
  background-color: {t['accent']};
  border-color: {t['accent_deep']};
}}

/* === Custom Mahou Shoujo Notifications === */
#XfceNotifyWindow {{
  background-color: {t['bg_notify']};
  color: {t['text']};
  border: 2px solid {t['accent_hover']};
  border-radius: 16px;
}}
#XfceNotifyWindow label {{
  color: {t['text']};
}}
#XfceNotifyWindow label#summary {{
  color: {t['accent_deep']};
  font-weight: bold;
}}
#XfceNotifyWindow button {{
  background-color: {t['bg_alt']};
  color: {t['text']};
  border: 1px solid {t['border']};
  border-radius: 10px;
}}
#XfceNotifyWindow button:hover {{
  background-color: {t['accent_hover']};
  color: {t['text_on_accent']};
}}
#XfceNotifyWindow progressbar trough {{
  background-color: {t['bg_alt']};
  border-radius: 99px;
}}
#XfceNotifyWindow progressbar progress {{
  background-color: {t['accent']};
  border-radius: 99px;
}}
"""


def render_starship_toml(t: dict) -> str:
    return f"""# Starship Prompt - Mahou Shoujo Theme: {t['name']} ({t['title']})

add_newline = true

format = \"\"\"
[╭─](bold bright-black)$username$hostname$directory$git_branch$git_status$python$nodejs$cmd_duration
[╰─](bold bright-black)$character\"\"\"

[username]
show_always = true
style_user = "{t['starship_user']}"
style_root = "{t['starship_user']}"
format = "[$user]($style)"

[hostname]
ssh_only = false
format = "[@$hostname]({t['starship_host']}) "

[directory]
truncation_length = 4
truncate_to_repo = true
style = "{t['starship_dir']}"
format = "in [$path]($style) "

[git_branch]
symbol = "git:"
style = "{t['starship_git']}"
format = "on [$symbol$branch]($style) "

[git_status]
style = "bold red"
format = "([$all_status$ahead_behind]($style) )"

[cmd_duration]
min_time = 2_000
style = "bold yellow"
format = "took [$duration]($style) "

[character]
success_symbol = "[❯]({t['starship_ok']})"
error_symbol = "[✗](bold red)"
"""


def _run(cmd: list[str]) -> None:
    env = os.environ.copy()
    env.setdefault("DISPLAY", ":1.0")
    subprocess.run(cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def apply_wallpaper(image_path: str) -> None:
    if not image_path or not os.path.exists(image_path):
        return
    env = os.environ.copy()
    env.setdefault("DISPLAY", ":1.0")
    res = subprocess.run(
        ["xfconf-query", "-c", "xfce4-desktop", "-l"],
        env=env,
        capture_output=True,
        text=True,
    )
    props = res.stdout.splitlines() if res.returncode == 0 else []
    updated = False
    for prop in props:
        if prop.endswith("/last-image"):
            _run(["xfconf-query", "-c", "xfce4-desktop", "-p", prop, "-s", image_path])
            style_prop = prop.rsplit("/", 1)[0] + "/image-style"
            _run(["xfconf-query", "-c", "xfce4-desktop", "-p", style_prop, "-s", "5"])
            updated = True
    if not updated:
        for mon in ("monitor0", "monitorVNC-0"):
            for ws in ("workspace0", "workspace1"):
                base = f"/backdrop/screen0/{mon}/{ws}"
                _run(["xfconf-query", "-c", "xfce4-desktop", "-p", f"{base}/last-image", "-n", "-t", "string", "-s", image_path])
                _run(["xfconf-query", "-c", "xfce4-desktop", "-p", f"{base}/image-style", "-n", "-t", "int", "-s", "5"])


def apply_terminal_theme(t: dict) -> None:
    props = {
        "/color-foreground": t["term_fg"],
        "/color-background": t["term_bg"],
        "/color-cursor": t["term_cursor"],
        "/color-palette": t["term_palette"],
        "/color-selection-background": t["term_sel_bg"],
        "/color-bold": t["term_bold"],
    }
    for prop, val in props.items():
        _run(["xfconf-query", "-c", "xfce4-terminal", "-p", prop, "-n", "-t", "string", "-s", val])


def apply_theme(
    theme_id: str,
    wallpaper_path: str | None = None,
    apply_desktop: bool = True,
    apply_terminal: bool = True,
    apply_wp: bool = True,
) -> dict:
    t = THEMES[theme_id]
    if apply_desktop:
        GTK_CSS_PATH.parent.mkdir(parents=True, exist_ok=True)
        GTK_CSS_PATH.write_text(render_gtk_css(t), encoding="utf-8")
        _run(["xfce4-panel", "-r"])

    if apply_terminal:
        apply_terminal_theme(t)
        STARSHIP_PATH.parent.mkdir(parents=True, exist_ok=True)
        STARSHIP_PATH.write_text(render_starship_toml(t), encoding="utf-8")

    if apply_wp:
        wp = wallpaper_path or t["default_wallpaper"]
        apply_wallpaper(wp)

    _run([
        "notify-send",
        "-i", "preferences-desktop-theme",
        f"✨ {t['name']} — {t['title']}",
        t["quote"],
    ])
    return t
