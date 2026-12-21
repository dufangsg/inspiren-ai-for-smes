"""SVG visual helpers for sme.inspirentech.co Insights articles.

Site palette: navy #14213D, green #3A7D44, amber #E8A317, grey #5A6275.
Every function returns a self-contained <svg> string with role="img" and an aria-label.
"""
import html

NAVY, GREEN, AMBER, GREY = "#14213D", "#3A7D44", "#E8A317", "#5A6275"
E = html.escape


def stats(title, cards, source, aria):
    """Up to 4 key-number cards. cards = [(number, line1, line2), ...]. Last two are highlighted green."""
    n = len(cards)
    gap, x0, total = 12, 24, 712
    w = (total - gap * (n - 1)) / n
    out = [f"<svg viewBox='0 0 760 250' role='img' aria-label='{E(aria)}'>",
           f"<text x='24' y='32' font-size='16' font-weight='600' fill='{NAVY}'>{E(title)}</text>"]
    for i, (num, l1, l2) in enumerate(cards):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        hi = i >= n - 2 and n > 2
        fill, stroke, sw = ("#E8F1E9", GREEN, 2) if hi else ("#FFFFFF", GREY, 1.25)
        fs = 38 if len(num) <= 5 else 28 if len(num) <= 8 else 25
        out.append(f"<rect x='{x:.0f}' y='56' width='{w:.0f}' height='150' rx='10' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>")
        out.append(f"<text x='{cx:.1f}' y='118' text-anchor='middle' font-size='{fs}' font-weight='700' fill='{NAVY}'>{E(num)}</text>")
        out.append(f"<text x='{cx:.1f}' y='150' text-anchor='middle' font-size='12.5' fill='{NAVY}'>{E(l1)}</text>")
        out.append(f"<text x='{cx:.1f}' y='168' text-anchor='middle' font-size='12.5' fill='{NAVY}'>{E(l2)}</text>")
    out.append(f"<text x='24' y='234' font-size='11' fill='{GREY}'>{E(source)}</text></svg>")
    return "".join(out)


def bars(title, rows, source, aria, unit_scale=None):
    """Horizontal bars. rows = [(label, value, value_label), ...]. Longest bar ~420px."""
    top, rh, x0 = 70, 54, 230
    mx = max(v for _, v, _ in rows) or 1
    scale = unit_scale or 420 / mx
    h = top + rh * len(rows) + 40
    out = [f"<svg viewBox='0 0 760 {h}' role='img' aria-label='{E(aria)}'>",
           f"<rect x='0' y='0' width='760' height='{h}' rx='16' fill='#F4F6F9'/>",
           f"<text x='24' y='40' font-size='16' font-weight='600' fill='{NAVY}'>{E(title)}</text>"]
    y = top
    for i, (name, val, label) in enumerate(rows):
        w = max(val * scale, 2)
        out.append(f"<text x='24' y='{y+26}' font-size='13' fill='{NAVY}'>{E(name)}</text>")
        out.append(f"<rect x='{x0}' y='{y+8}' width='{w:.0f}' height='28' rx='6' fill='{NAVY if i == 0 else GREEN}'/>")
        out.append(f"<text x='{x0 + w + 10:.0f}' y='{y+27}' font-size='13' font-weight='700' fill='{NAVY}'>{E(label)}</text>")
        y += rh
    out.append(f"<text x='24' y='{y+18}' font-size='11' fill='{GREY}'>{E(source)}</text></svg>")
    return "".join(out)


def steps(title, items, aria):
    """Vertical numbered steps with arrows. items = [(heading, detail), ...]. Last step highlighted."""
    top, bh, gap = 60, 56, 28
    h = top + len(items) * (bh + gap) - gap + 24
    out = [f"<svg viewBox='0 0 760 {h}' role='img' aria-label='{E(aria)}'>",
           f"<defs><marker id='st-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='{GREY}'/></marker></defs>",
           f"<text x='24' y='34' font-size='16' font-weight='600' fill='{NAVY}'>{E(title)}</text>"]
    for i in range(len(items) - 1):
        y1 = top + i * (bh + gap) + bh
        out.append(f"<path d='M380 {y1} V{y1+gap}' stroke='{GREY}' stroke-width='1.5' fill='none' marker-end='url(#st-arrow)'/>")
    for i, (head, detail) in enumerate(items):
        y = top + i * (bh + gap)
        last = i == len(items) - 1
        fill, stroke, sw = ("#E8F1E9", GREEN, 2) if last else ("#FFFFFF", GREY, 1.25)
        out.append(f"<rect x='100' y='{y}' width='560' height='{bh}' rx='8' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>")
        out.append(f"<text x='116' y='{y+24}' font-size='14' font-weight='600' fill='{NAVY}'>{E(head)}</text>")
        out.append(f"<text x='116' y='{y+42}' font-size='11.5' fill='{GREY}'>{E(detail)}</text>")
    out.append("</svg>")
    return "".join(out)


def compare(title, left_head, left_items, right_head, right_items, aria, source=""):
    """Two columns side by side: left in amber tone (before / risk), right in green (after / better)."""
    n = max(len(left_items), len(right_items))
    h = 96 + n * 34 + (40 if source else 20)
    out = [f"<svg viewBox='0 0 760 {h}' role='img' aria-label='{E(aria)}'>",
           f"<text x='24' y='32' font-size='16' font-weight='600' fill='{NAVY}'>{E(title)}</text>"]
    for x, head, items, fill, stroke in ((24, left_head, left_items, "#FDF5E3", AMBER), (392, right_head, right_items, "#E8F1E9", GREEN)):
        out.append(f"<rect x='{x}' y='50' width='344' height='{n*34+40}' rx='12' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>")
        out.append(f"<text x='{x+18}' y='76' font-size='14' font-weight='700' fill='{NAVY}'>{E(head)}</text>")
        for j, it in enumerate(items):
            out.append(f"<text x='{x+18}' y='{106 + j*34}' font-size='12.5' fill='{NAVY}'>{E(it)}</text>")
    if source:
        out.append(f"<text x='24' y='{h-12}' font-size='11' fill='{GREY}'>{E(source)}</text>")
    out.append("</svg>")
    return "".join(out)
