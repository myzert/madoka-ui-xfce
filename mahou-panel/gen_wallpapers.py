"""Generate 1920x1080 Mahou Shoujo themed wallpapers using PyCairo."""

import math
from pathlib import Path
import cairo

from themes import THEMES, WALLPAPER_DIR


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))


def draw_magic_circle(ctx: cairo.Context, cx: float, cy: float, radius: float, color: tuple[float, float, float], alpha: float) -> None:
    r, g, b = color
    ctx.save()
    ctx.translate(cx, cy)

    # Outer rings
    ctx.set_source_rgba(r, g, b, alpha)
    ctx.set_line_width(3.0)
    ctx.arc(0, 0, radius, 0, 2 * math.pi)
    ctx.stroke()

    ctx.set_line_width(1.5)
    ctx.arc(0, 0, radius * 0.92, 0, 2 * math.pi)
    ctx.stroke()
    ctx.arc(0, 0, radius * 0.65, 0, 2 * math.pi)
    ctx.stroke()

    # 8-pointed star / sacred geometry
    for offset in (0, math.pi / 4):
        ctx.begin() if hasattr(ctx, "begin") else None
        for i in range(4):
            ang = offset + i * (math.pi / 2)
            x = math.cos(ang) * radius * 0.92
            y = math.sin(ang) * radius * 0.92
            if i == 0:
                ctx.move_to(x, y)
            else:
                ctx.line_to(x, y)
        ctx.close_path()
        ctx.set_source_rgba(r, g, b, alpha * 0.75)
        ctx.set_line_width(2.0)
        ctx.stroke()

    # Small orbital gems
    for i in range(12):
        ang = i * (2 * math.pi / 12)
        gx = math.cos(ang) * radius * 0.785
        gy = math.sin(ang) * radius * 0.785
        ctx.arc(gx, gy, 5.0, 0, 2 * math.pi)
        ctx.set_source_rgba(r, g, b, alpha * 0.9)
        ctx.fill()

    # Center Soul Gem silhouette
    ctx.save()
    ctx.set_source_rgba(r, g, b, alpha * 0.45)
    ctx.move_to(0, -radius * 0.28)
    ctx.curve_to(radius * 0.22, -radius * 0.14, radius * 0.22, radius * 0.16, 0, radius * 0.30)
    ctx.curve_to(-radius * 0.22, radius * 0.16, -radius * 0.22, -radius * 0.14, 0, -radius * 0.28)
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_source_rgba(r, g, b, alpha)
    ctx.set_line_width(2.5)
    ctx.stroke()
    ctx.restore()

    ctx.restore()


def draw_sparkle(ctx: cairo.Context, x: float, y: float, size: float, color: tuple[float, float, float], alpha: float) -> None:
    r, g, b = color
    ctx.save()
    ctx.translate(x, y)
    ctx.set_source_rgba(r, g, b, alpha)
    ctx.move_to(0, -size)
    ctx.curve_to(size * 0.1, -size * 0.1, size * 0.1, -size * 0.1, size, 0)
    ctx.curve_to(size * 0.1, size * 0.1, size * 0.1, size * 0.1, 0, size)
    ctx.curve_to(-size * 0.1, size * 0.1, -size * 0.1, size * 0.1, -size, 0)
    ctx.curve_to(-size * 0.1, -size * 0.1, -size * 0.1, -size * 0.1, 0, -size)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def generate_all() -> list[Path]:
    WALLPAPER_DIR.mkdir(parents=True, exist_ok=True)
    w, h = 1920, 1080
    generated = []

    sparkle_coords = [
        (240, 210, 18), (420, 780, 14), (1560, 230, 22), (1680, 740, 16),
        (1320, 180, 12), (610, 260, 10), (1440, 860, 20), (310, 520, 12),
        (1750, 420, 14), (860, 160, 11), (1080, 910, 15), (190, 880, 16),
    ]

    for tid, t in THEMES.items():
        out_path = WALLPAPER_DIR / f"{tid}.png"
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        ctx = cairo.Context(surface)

        c1 = hex_to_rgb(t["wp_grad"][0])
        c2 = hex_to_rgb(t["wp_grad"][1])
        c3 = hex_to_rgb(t["wp_grad"][2])
        accent = hex_to_rgb(t["accent"])

        # Smooth diagonal background gradient
        pat = cairo.LinearGradient(0, 0, w, h)
        pat.add_color_stop_rgb(0.0, *c1)
        pat.add_color_stop_rgb(0.55, *c2)
        pat.add_color_stop_rgb(1.0, *c3)
        ctx.set_source(pat)
        ctx.paint()

        # Soft radial glow in center
        rad = cairo.RadialGradient(w * 0.5, h * 0.5, 40, w * 0.5, h * 0.5, 650)
        if t["is_dark"]:
            rad.add_color_stop_rgba(0.0, accent[0], accent[1], accent[2], 0.28)
            rad.add_color_stop_rgba(1.0, accent[0], accent[1], accent[2], 0.0)
        else:
            rad.add_color_stop_rgba(0.0, 1.0, 1.0, 1.0, 0.55)
            rad.add_color_stop_rgba(1.0, 1.0, 1.0, 1.0, 0.0)
        ctx.set_source(rad)
        ctx.paint()

        # Magic circle motif
        motif_color = (1.0, 1.0, 1.0) if not t["is_dark"] else (0.92, 0.80, 1.0)
        draw_magic_circle(ctx, w * 0.5, h * 0.48, 320, motif_color, 0.55 if not t["is_dark"] else 0.40)

        # Sparkles
        for sx, sy, ssz in sparkle_coords:
            draw_sparkle(ctx, sx, sy, ssz, motif_color, 0.7)

        # Subtle character watermark bottom-right
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(26)
        ctx.set_source_rgba(*motif_color, 0.65)
        ctx.move_to(w - 360, h - 55)
        ctx.show_text(f"✦ {t['name']} • {t['title']}")

        surface.write_to_png(str(out_path))
        generated.append(out_path)

    return generated


if __name__ == "__main__":
    paths = generate_all()
    for p in paths:
        print(f"Generated: {p}")
