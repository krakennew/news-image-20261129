#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Fresh build for make.fun competition news-image-20261129.
Deterministic: no clock, no network, fixed layout and copy.
Run:  python3 draw_news.py   (writes entry.png next to this file)
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 22
CW = W - 2 * MARGIN  # 980

PAPER = (246, 241, 231)
CARD = (255, 255, 255)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RULE = (184, 174, 152)
RED = (185, 28, 28)
BORDER = (216, 208, 188)

REGION_COLORS = {
    "EUROPE": (29, 78, 216),
    "ASIA": (180, 83, 9),
    "MIDEAST": (15, 118, 110),
    "AMERICAS": (21, 128, 61),
    "SPORT": (190, 24, 93),
    "TECH": (109, 40, 217),
    "PACIFIC": (3, 105, 161),
}

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def font(name, size):
    return ImageFont.truetype(name, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text to at most max_lines; ellipsize the last line if needed."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    while lines and draw.textlength(lines[-1] + " ...", font=fnt) > max_w:
        lines[-1] = lines[-1][:-1]
    lines[-1] = lines[-1].rstrip() + " ..."
    return lines


def draw_globe(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=color, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=color, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 180, fill=color, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 180, 360, fill=color, width=2)


def draw_ballot(d, x, y, s, color):
    # simple ballot box: box + slot + paper slip + tick
    d.rectangle([x, y + s // 3, x + s, y + s], outline=color, width=4)
    d.line([x + s // 4, y + s // 3 + 6, x + 3 * s // 4, y + s // 3 + 6],
           fill=color, width=4)
    d.rectangle([x + s // 4, y, x + 3 * s // 4, y + s // 3],
                outline=color, width=3)
    d.line([x + s // 5, y + 2 * s // 3, x + 2 * s // 5, y + 5 * s // 6],
           fill=RED, width=5)
    d.line([x + 2 * s // 5, y + 5 * s // 6, x + 4 * s // 5, y + s // 2],
           fill=RED, width=5)


def card(d, x, y, w, h, region, headline, body,
         head_size=15, body_size=12, head_lines=2, body_lines=2):
    color = REGION_COLORS.get(region, INK)
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=color)
    tx = x + 10
    ty = y + 10
    tag_f = font(SANS_B, 10)
    d.text((tx, ty), region, font=tag_f, fill=color)
    ty += 16
    head_f = font(SERIF_B, head_size)
    for line in fit_lines(d, headline, head_f, w - 20, head_lines):
        d.text((tx, ty), line, font=head_f, fill=INK)
        ty += head_size + 4
    ty += 2
    body_f = font(SANS, body_size)
    for line in fit_lines(d, body, body_f, w - 20, body_lines):
        d.text((tx, ty), line, font=body_f, fill=MUTED)
        ty += body_size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    draw_globe(d, 62, 52, 30, INK)
    title_f = font(SERIF_B, 52)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2 + 18, 14), title, font=title_f, fill=INK)
    sub_f = font(SANS_B, 19)
    sub = "SUNDAY 29 NOVEMBER 2026  •  59 STORIES FROM FIVE CONTINENTS"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 76), sub, font=sub_f, fill=RED)
    d.line([MARGIN, 104, W - MARGIN, 104], fill=INK, width=3)
    d.line([MARGIN, 108, W - MARGIN, 108], fill=INK, width=1)

    # ---- lead story: Spain votes ----
    lx, ly, lw, lh = MARGIN, 116, CW, 128
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=BORDER, width=1)
    d.rectangle([lx, ly, lx + lw, ly + 5], fill=RED)
    d.text((lx + 14, ly + 14), "SPAIN DECIDES", font=font(SANS_B, 11),
           fill=RED)
    lead_head = "Spain votes in snap election as right leads polls"
    lh_f = font(SERIF_B, 29)
    head_lines = fit_lines(d, lead_head, lh_f, 780, 2)
    for i, line in enumerate(head_lines):
        d.text((lx + 14, ly + 36 + i * 34), line, font=lh_f, fill=INK)
    lead_body = ("Sánchez defies polls that put the PP and Vox near a majority; "
                 "housing and living costs dominated the campaign. "
                 "All 350 Congress seats are at stake.")
    lb_f = font(SANS, 14)
    body_y = ly + 36 + len(head_lines) * 34 + 6
    for i, line in enumerate(fit_lines(d, lead_body, lb_f, 780, 2)):
        d.text((lx + 14, body_y + i * 19), line, font=lb_f, fill=MUTED)
    draw_ballot(d, lx + lw - 108, ly + 34, 72, INK)

    # ---- second row: 4 cards ----
    row4 = [
        ("ASIA", "KMT holds Taipei as DPP doubles its local map",
         "Chiang Wan-an re-elected with 53.7%; the DPP retakes Taichung."),
        ("ASIA", "School blast kills 10, wounds 110 in Kunar",
         "Mostly children hurt as a blast at a school near Asadabad is "
         "blamed on a mining explosives depot."),
        ("ASIA", "Wedding strike kills 21 in Myanmar",
         "Junta air strike hits a wedding in Moe Bye; five children "
         "among the dead, 40 more wounded."),
        ("EUROPE", "Russia says it downed 1,246 drones in a night",
         "Near-record tally as nine civilians are reported killed "
         "across Ukraine on Saturday."),
    ]
    cw4 = 237
    gap = 10
    y4 = 254
    h4 = 128
    for i, (region, head, body) in enumerate(row4):
        x = MARGIN + i * (cw4 + gap)
        card(d, x, y4, cw4, h4, region, head, body,
             head_size=15, body_size=12, head_lines=2, body_lines=3)

    # ---- grid: 12 cards, 4 cols x 3 rows ----
    grid = [
        ("MIDEAST", "Israeli strike kills two MSF watchmen",
         "Drone hits the Gaza City clinic; MSF calls it a direct attack."),
        ("MIDEAST", "US disables ship running Iran blockade",
         "Pacific Archer hit in the Gulf of Oman; crew unharmed."),
        ("AMERICAS", "Court rejects bid to halt Falklands oil",
         "ITLOS votes 18–3; Sea Lion drilling can go ahead."),
        ("ASIA", "Japan eyes ¥56.3tn defence plan",
         "Five-year spending from 2027, below the military's ask."),
        ("EUROPE", "UK net migration lowest since 1997",
         "Falls to 77,000 in the year to June 2026, ONS figures show."),
        ("MIDEAST", "Netanyahu offers rival the premiership first",
         "Unity plan would let Eisenkot serve as PM first."),
        ("SPORT", "Alcaraz powers Spain into Davis Cup final",
         "Spain beats Britain 2–0; the final is next."),
        ("AMERICAS", "5.0 quake rattles Los Angeles",
         "Offshore tremor felt across the LA area; no major damage."),
        ("TECH", "Hackers breach USAF flagship cloud",
         "Cloud One platform breached; critical parts said unaffected."),
        ("PACIFIC", "NZ vote ends in deadlock",
         "Ruling coalition falls short; an outsider is kingmaker."),
        ("SPORT", "Gukesh–Sindarov level at 2–2",
         "Game 4 of the world title match ends in a fourth draw."),
        ("ASIA", "Erdoğan approves Mecca defence pact",
         "Turkey signs the joint defence deal with Pakistan and Saudi."),
    ]
    y_grid = 392
    h_grid = 96
    gap_g = 8
    for r in range(3):
        for c in range(4):
            region, head, body = grid[r * 4 + c]
            x = MARGIN + c * (cw4 + gap)
            y = y_grid + r * (h_grid + gap_g)
            card(d, x, y, cw4, h_grid, region, head, body,
                 head_size=13, body_size=11, head_lines=2, body_lines=2)

    # ---- ALSO TODAY strip ----
    strip_y = 712
    d.text((MARGIN, strip_y), "ALSO TODAY", font=font(SANS_B, 15), fill=INK)
    d.line([MARGIN + 118, strip_y + 9, W - MARGIN, strip_y + 9],
           fill=RULE, width=2)
    also = [
        "India: bill would freeze Lok Sabha seat shares to 2051",
        "8 migrants dead after boat rescue off Canary Islands",
        "France: far-right vigilantes inflame unrest, officials say",
        "Brazilians 'duped' into fighting for Russia, NYT reports",
        "Canada court largely upholds Quebec secularism law",
        "Venezuela capitulates to US pressure, reports say",
        "Iran blames Europe after Italians killed in Kuwait strike",
        "Australia: graduates to pay $1,500 more to stay on",
        "Qatar GP: Russell beats champion Antonelli to pole",
        "Cricket: Pant passes Stokes as top six-hitter in Tests",
        "Lyon dropped after 13 years as Australia's spinner",
        "Iran claims control of northern Indian Ocean waters",
        "Yemen: coalition destroys 50 Houthi targets",
        "Syria: freed from notorious prison, still trapped",
        "Taiwan: 33 Chinese warplanes circled island on Friday",
        "Spain: Urda rail crash that killed 69 shadowed campaign",
        "Ukraine: Kyiv power sites hit; laser downs jet drone",
        "WHO chief calls MSF clinic strike 'outrageous'",
        "US: Trump aides moved to military housing amid threats",
        "India: pension funds urged into venture capital",
        "AI 'nearing break' of decades-old encryption, experts say",
        "Durov: outdated iPhones targeted in large-scale hacks",
        "NASA's Hera sees DART asteroid crater up close",
        "Sarajevo probes incitement case against Miran Zupanič",
        "Bryansk: drone hits bus, nine people wounded",
        "Myanmar: Mrauk-U strike kills about 10 in Rakhine",
        "Taiwan: DPP doubles local footprint, 5 governments to 10",
        "Israel: Eisenkot–Netanyahu coalition talks set for today",
        "Japan: Takaichi to finalise defence plan within days",
        "India: BJP hails women's quota, delimitation reforms",
        "Hockey India elections cleared by Supreme Court",
        "Constitution march planned for 12 Dec in Bhopal",
        "Railways opens Ayodhya–Janakpur train bookings",
        "China tests new Taiwan landing tactics in drills",
        "Peru: eight killed in military helicopter crash",
        "Russia: 400+ drones aimed at Moscow overnight",
        "Ukraine: 141 of 162 Russian drones downed overnight",
        "Taiwan: Shen concedes Taipei race to Chiang",
        "Spain: PP–Vox seen winning 190–203 of 350 seats",
        "Myanmar: toll from three days of strikes passes 60",
        "Kunar: depot negligence blamed for school blast",
        "Falklands: Sea Lion field holds 1.7bn barrels of oil",
    ]
    assert len(also) == 42, len(also)
    rows = 14
    cols = 3
    col_w = (CW - 2 * 16) // cols
    sy = strip_y + 26
    row_h = 19
    for i, item in enumerate(also):
        r, c = divmod(i, cols)
        x = MARGIN + c * (col_w + 16)
        y = sy + r * row_h
        fnt = font(SANS, 11)
        text = "•  " + item
        if d.textlength(text, font=fnt) > col_w:
            fnt = font(SANS, 10)
        if d.textlength(text, font=fnt) > col_w:
            while d.textlength(text + "…", font=fnt) > col_w:
                text = text[:-1]
            text = text.rstrip() + "…"
        d.text((x, y), text, font=fnt, fill=INK)

    # ---- footer ----
    fy = 1004
    d.line([MARGIN, fy, W - MARGIN, fy], fill=RULE, width=1)
    foot = ("59 stories  •  Reported 29 November 2026  •  "
            "Sources: Reuters, AP, AFP, MSF, ITLOS, UN News")
    ff = font(SANS, 11)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, fy + 6), foot, font=ff, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
