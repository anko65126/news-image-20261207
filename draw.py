"""Render the 7 December 2026 newspaper front page to entry.png.

Run once at build time (Pillow is available here, not in the
grader). The bundled entry.png is what main.py copies to /output.
Layout: masthead, one lead story with an illustration, four small
stories in a grid, and a bottom ticker band. 1024x1024.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (176, 42, 32)
NAVY = (29, 58, 95)
SEA = (62, 110, 150)
SAND = (222, 205, 165)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tanker(draw, x, y, s, burning):
    hull = [(x, y), (x + 150 * s, y), (x + 138 * s, y + 22 * s), (x + 12 * s, y + 22 * s)]
    draw.polygon(hull, fill=(40, 40, 48))
    draw.rectangle([x + 18 * s, y - 16 * s, x + 58 * s, y], fill=(70, 70, 80))
    draw.rectangle([x + 100 * s, y - 24 * s, x + 128 * s, y], fill=(70, 70, 80))
    if burning:
        for dx, dy, r in [(70, -34, 16), (88, -46, 12), (56, -44, 10)]:
            draw.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=(232, 116, 32))
        draw.ellipse([x + 62 * s, y - 52 * s, x + 82 * s, y - 34 * s], fill=(250, 190, 60))


def mine(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 30, 30))
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)]:
        draw.line([cx, cy, cx + dx * (r + 7), cy + dy * (r + 7)], fill=(30, 30, 30), width=3)


def jet(draw, x, y, s):
    body = [(x, y), (x + 120 * s, y - 8 * s), (x + 150 * s, y), (x + 120 * s, y + 8 * s), (x + 40 * s, y + 8 * s)]
    draw.polygon(body, fill=(60, 64, 74))
    draw.polygon([(x + 55 * s, y + 4 * s), (x + 85 * s, y + 4 * s), (x + 70 * s, y + 30 * s)], fill=(60, 64, 74))
    draw.polygon([(x + 8 * s, y - 4 * s), (x + 26 * s, y - 4 * s), (x + 14 * s, y - 22 * s)], fill=(60, 64, 74))


def illustration(draw):
    x0, y0, x1, y1 = 566, 216, 980, 452
    draw.rectangle([x0, y0, x1, y1], fill=(196, 220, 238), outline=INK, width=3)
    # land masses top-left and bottom-right, sea channel between
    draw.polygon([(x0, y0), (x0 + 190, y0), (x0 + 120, y0 + 110), (x0, y0 + 150)], fill=SAND)
    draw.polygon([(x1, y1), (x1 - 200, y1), (x1 - 120, y1 - 110), (x1, y1 - 150)], fill=SAND)
    draw.text((x0 + 16, y0 + 12), "IRAN", font=font(SANS_B, 17), fill=GREY)
    draw.text((x1 - 80, y1 - 128), "OMAN", font=font(SANS_B, 17), fill=GREY)
    draw.text((x0 + 92, y0 + 100), "STRAIT OF HORMUZ", font=font(SANS_B, 16), fill=NAVY)
    tanker(draw, x0 + 60, y0 + 150, 1.0, True)
    tanker(draw, x0 + 240, y0 + 178, 0.8, True)
    mine(draw, x0 + 96, y0 + 188, 9)
    mine(draw, x0 + 300, y0 + 148, 8)
    mine(draw, x0 + 200, y0 + 200, 7)
    jet(draw, x0 + 230, y0 + 44, 0.9)
    # parachute under the jet
    px, py = x0 + 300, y0 + 92
    draw.arc([px - 22, py - 14, px + 22, py + 18], start=180, end=360, fill=RED, width=4)
    draw.line([px - 20, py, px, py + 20], fill=RED, width=2)
    draw.line([px + 20, py, px, py + 20], fill=RED, width=2)
    draw.ellipse([px - 4, py + 18, px + 4, py + 30], fill=INK)
    draw.rectangle([x0 + 4, y1 - 44, x1 - 4, y1 - 4], fill=PAPER)
    draw.text((x0 + 10, y1 - 40), "Two tankers burn after mine strikes;", font=font(SANS, 15), fill=INK)
    draw.text((x0 + 10, y1 - 21), "an F-16 pilot ejects nearby and is rescued.", font=font(SANS, 15), fill=INK)


def small_story(draw, x, y, w, kicker, headline, body, icon):
    draw.text((x, y), kicker, font=font(SANS_B, 17), fill=RED)
    hy = text_block(draw, x, y + 24, headline, font(SERIF_B, 25), w - 64, 29)
    text_block(draw, x, hy + 4, body, font(SANS, 18), w, 23)
    ix, iy = x + w - 52, y + 6
    if icon == "cross":
        draw.rectangle([ix + 16, iy, ix + 28, iy + 44], fill=RED)
        draw.rectangle([ix, iy + 16, ix + 44, iy + 28], fill=RED)
    elif icon == "flame":
        draw.ellipse([ix + 8, iy + 10, ix + 36, iy + 44], fill=(232, 116, 32))
        draw.ellipse([ix + 16, iy + 22, ix + 28, iy + 42], fill=(250, 190, 60))
    elif icon == "marble":
        draw.ellipse([ix + 6, iy + 6, ix + 38, iy + 38], fill=NAVY)
        draw.ellipse([ix + 14, iy + 12, ix + 24, iy + 22], fill=WHITE)
    elif icon == "burst":
        for dx, dy in [(22, 2), (40, 12), (42, 32), (22, 42), (4, 32), (2, 12)]:
            draw.line([ix + 22, iy + 22, ix + dx, iy + dy], fill=RED, width=4)
        draw.ellipse([ix + 15, iy + 15, ix + 29, iy + 29], fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    title = "THE WORLD DAILY"
    tf = font(SERIF_B, 66)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    sub = "MONDAY 7 DECEMBER 2026  ·  WORLD EDITION  ·  ONE DAY, ONE PAGE"
    sf = font(SANS_B, 21)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 104), sub, font=sf, fill=GREY)
    d.line([44, 136, 980, 136], fill=INK, width=4)
    d.line([44, 144, 980, 144], fill=INK, width=1)

    # lead story
    d.text((44, 158), "STRAIT OF HORMUZ — MIDDLE EAST", font=font(SANS_B, 19), fill=RED)
    d.text((44, 182), "Tankers Mined in", font=font(SERIF_B, 46), fill=INK)
    d.text((44, 232), "Hormuz; U.S. F-16", font=font(SERIF_B, 46), fill=INK)
    d.text((44, 282), "Down Nearby", font=font(SERIF_B, 46), fill=INK)
    lead = (
        "Iran said two tankers caught fire after striking mines in the "
        "Strait of Hormuz, the chokepoint for a fifth of the world's "
        "oil. Hours later a U.S. F-16 crashed nearby after another "
        "U.S. aircraft targeted it by mistake; the pilot was rescued. "
        "Shipping slowed as navies warned of more mines."
    )
    y = text_block(d, 44, 338, lead, font(SANS, 19), 496, 23)
    d.rectangle([44, 478, 540, 536], outline=NAVY, width=2)
    d.text((56, 487), "AT A GLANCE: 2 tankers burning · 1 jet lost · pilot safe", font=font(SANS_B, 16), fill=NAVY)
    d.text((56, 508), "Oil route at risk: ~20% of world supply", font=font(SANS, 17), fill=INK)
    illustration(d)

    d.line([44, 548, 980, 548], fill=INK, width=3)

    # four small stories, 2x2
    small_story(
        d, 44, 562, 452, "GAZA — ISRAEL",
        "Strike kills Hamas military chief",
        "An Israeli airstrike killed Hamas's military chief and three senior commanders in Gaza. Eisenkot says he can form a government.",
        "burst",
    )
    small_story(
        d, 528, 562, 452, "DR CONGO — HEALTH",
        "Fighting derails Ebola response",
        "Deadly fighting halted Ebola work in eastern Congo. The WHO said two men carrying response supplies were killed in an armed attack.",
        "cross",
    )
    d.line([44, 726, 980, 726], fill=GREY, width=1)
    small_story(
        d, 44, 738, 452, "CHINA — FUJIAN",
        "Tunnel fire kills 26 people",
        "A truck fire inside a highway tunnel in Fujian province killed 26 people, officials said. Investigators are examining how the blaze trapped vehicles.",
        "flame",
    )
    small_story(
        d, 528, 738, 452, "GAMBIA — ELECTION",
        "Barrow wins third term",
        "President Adama Barrow clinched a third term in Gambia's presidential vote, cast with marbles dropped into drums instead of paper ballots.",
        "marble",
    )

    # bottom band
    d.rectangle([44, 890, 980, 990], fill=NAVY)
    d.text((60, 898), "ALSO TODAY", font=font(SANS_B, 19), fill=(250, 210, 90))
    band = [
        "Bitcoin rebounds 6% to ~$47,000 near a 3-year low  ·  Man City ruling: leaders knew of revenue scheme",
        "U.S. swimmers set world records in all 9 relays  ·  Meta removes 1.5M teen accounts under Australia ban",
        "Nigeria attack toll reaches 80  ·  Russian strikes wound 24 in Zaporizhzhia  ·  Pakistan mine attack kills 16",
    ]
    by = 924
    for line in band:
        d.text((60, by), line, font=font(SANS, 16), fill=WHITE)
        by += 20

    foot = "The World Daily — Monday 7 December 2026"
    ff = font(SANS, 15)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 996), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
