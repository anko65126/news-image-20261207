from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 28)
MUTED = (92, 90, 86)
ACCENT = (160, 32, 28)
SKY = (38, 52, 84)
FLAME = (232, 116, 36)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, max_w, fill=INK, leading=6):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def rule(draw, y, x0=40, x1=984, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def draw_lead_scene(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    base = y1
    towers = [(x0 + 30, 120), (x0 + 110, 190), (x0 + 205, 150), (x0 + 410, 165),
              (x0 + 500, 200), (x0 + 600, 130), (x0 + 690, 175), (x0 + 790, 120)]
    for tx, th in towers:
        draw.rectangle([tx, base - th, tx + 62, base], fill=(18, 24, 40))
        for wy in range(base - th + 12, base - 10, 18):
            for wx in range(tx + 8, tx + 54, 14):
                if (wx * 7 + wy * 3) % 5:
                    draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 210, 120))
    cx = x0 + 330
    draw.polygon([(cx - 60, base), (cx, base - 185), (cx + 60, base)], fill=(28, 38, 62))
    draw.ellipse([cx - 13, base - 130, cx + 13, base - 104], fill=(250, 205, 90))
    dx, dy = cx + 140, y0 + 46
    draw.line([(dx - 50, dy + 22), (cx + 16, base - 118)], fill=(200, 200, 210), width=3)
    draw.ellipse([dx - 12, dy - 7, dx + 12, dy + 7], fill=(220, 220, 225))
    for r, col in [(30, FLAME), (20, (245, 170, 60)), (11, (252, 225, 140))]:
        draw.ellipse([cx + 3 - r, base - 124 - r, cx + 3 + r, base - 124 + r], fill=col)
    draw.rectangle([x0, base - 46, x1, base], fill=(20, 60, 92))
    for sx in (x0 + 90, x1 - 190):
        draw.rectangle([sx, base - 58, sx + 110, base - 40], fill=(12, 16, 24))
        draw.polygon([(sx + 40, base - 58), (sx + 58, base - 96), (sx + 76, base - 58)], fill=FLAME)
    draw.text((x0 + 14, y0 + 10), "RIYADH  /  STRAIT OF HORMUZ", font=font(SANS_B, 20), fill=(235, 238, 245))


def small_story(draw, x, y, w, kicker, head, body):
    draw.text((x, y), kicker, font=font(SANS_B, 17), fill=ACCENT)
    y += 24
    y = text_block(draw, (x, y), head, font(SERIF_B, 27), w, leading=3)
    y += 4
    y = text_block(draw, (x, y), body, font(SERIF, 19), w, fill=(52, 52, 56), leading=4)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.text((40, 26), "THE WORLD TODAY", font=font(SERIF_B, 64), fill=INK)
    d.text((742, 44), "MONDAY", font=font(SANS_B, 24), fill=INK)
    d.text((742, 74), "7 DEC 2026", font=font(SANS_B, 24), fill=ACCENT)
    rule(d, 108, w=4)
    d.text((40, 118), "One image for the day's news  -  Vol. 1  -  All the wires, none of the noise",
           font=font(SANS, 18), fill=MUTED)
    rule(d, 148, w=2)

    y = text_block(d, (40, 162), "Drone Hits Riyadh Tower as Tankers Burn in Hormuz",
                   font(SERIF_B, 52), 944, leading=4)
    y = text_block(d, (40, y + 2),
                   "Houthi claim strikes the capital's skyline while two tankers catch fire on mines "
                   "in the strait, and leaders in Doha warn the region is sliding faster than diplomacy.",
                   font(SERIF, 23), 944, fill=(52, 52, 56), leading=5)

    draw_lead_scene(d, (40, y + 14, 984, y + 224))
    cap_y = y + 238
    d.text((40, cap_y), "The Faisaliah tower under a night sky; below, the strait where the tankers burned.",
           font=font(SANS, 16), fill=MUTED)
    d.rectangle([40, cap_y + 22, 168, cap_y + 24], fill=ACCENT)

    grid_y = cap_y + 34
    rule(d, grid_y)
    col_w = 452
    small_story(d, 40, grid_y + 14, col_w, "SPACE",
                "China Tests a Weapon in Orbit",
                "Beijing used a space-based system to intercept a missile launched from the surface, "
                "a top U.S. officer said, calling the first such use a veil lifted on space warfare.")
    small_story(d, 532, grid_y + 14, col_w, "CHINA",
                "Tunnel Fire Kills 26",
                "A truck fire inside a highway tunnel in Fujian killed 26 people, state media reported, "
                "the deadliest road-tunnel blaze in decades. An investigation has begun.")
    row2 = grid_y + 172
    small_story(d, 40, row2, col_w, "UNITED STATES",
                "Schumer to Bow Out in 2028",
                "Senate Democratic leader Chuck Schumer said he will not seek reelection in 2028, "
                "setting up a rare open contest for his New York seat.")
    small_story(d, 532, row2, col_w, "AFRICA / SCIENCE",
                "Barrow Wins a Third Term",
                "Gambia's Barrow clinched a third presidential term, while China's Tianwen-2 "
                "collected its asteroid sample from Kamo'oalewa.")

    band_y = 936
    d.rectangle([0, band_y, W, H], fill=INK)
    band = ("ALSO TODAY:  Arkansas tornado injures dozens  -  Zaporizhzhia power restored after truce  -  "
            "Eisenkot bids to unseat Netanyahu  -  Gukesh draws again in Geneva")
    text_block(d, (40, band_y + 14), band, font(SANS_B, 19), 944, fill=(240, 238, 230), leading=4)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
