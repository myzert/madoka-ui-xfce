"""Generate crisp Material 3 Soul Gem SVG icons for each Mahou Shoujo character."""

from pathlib import Path
from themes import THEMES

ICON_DIR = Path("/root/.local/share/mahou-themes/icons")


def soul_gem_svg(accent: str, accent_deep: str, bg_soft: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <linearGradient id="gemGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_soft}"/>
      <stop offset="50%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent_deep}"/>
    </linearGradient>
    <linearGradient id="ringGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent_deep}"/>
    </linearGradient>
  </defs>
  <circle cx="32" cy="32" r="28" fill="{bg_soft}" stroke="url(#ringGrad)" stroke-width="2.5"/>
  <path d="M32 10 C42 18, 46 28, 44 38 C42 47, 36 52, 32 54 C28 52, 22 47, 20 38 C18 28, 22 18, 32 10 Z"
        fill="url(#gemGrad)" stroke="{accent_deep}" stroke-width="2"/>
  <ellipse cx="27" cy="24" rx="4" ry="7" transform="rotate(-18 27 24)" fill="#FFFFFF" opacity="0.55"/>
  <path d="M32 6 L33.5 9.5 L37 11 L33.5 12.5 L32 16 L30.5 12.5 L27 11 L30.5 9.5 Z" fill="#FFFFFF" opacity="0.9"/>
</svg>
"""


def generate_svgs() -> None:
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    for tid, t in THEMES.items():
        svg_path = ICON_DIR / f"soul-gem-{tid}.svg"
        svg_path.write_text(soul_gem_svg(t["accent"], t["accent_deep"], t["bg_alt"]), encoding="utf-8")
    # Main app icon uses Madoka's Soul Gem
    app_icon = ICON_DIR / "mahou-panel.svg"
    t = THEMES["madoka"]
    app_icon.write_text(soul_gem_svg(t["accent"], t["accent_deep"], t["bg_alt"]), encoding="utf-8")


if __name__ == "__main__":
    generate_svgs()
    print(f"Generated SVGs in {ICON_DIR}")
