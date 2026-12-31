"""Erzeugt Leisten-Grafik und Bootanimation neu: python3 tools/make_theme.py (braucht cairosvg)"""
from pathlib import Path
import cairosvg

SHARE = Path(__file__).resolve().parent.parent / "system_files/usr/share"
R, SH = 16, 10  # Eckenradius und Schattenbreite

def panel(opacity):
    o, items = [], []
    paint = f'class="ColorScheme-Background" fill="currentColor" style="fill:currentColor;fill-opacity:{opacity}"'
    line = 'class="ColorScheme-Text" fill="currentColor" style="fill:currentColor;fill-opacity:0.14"'
    corner = f"M0,{R} A{R},{R} 0 0 1 {R},0 V{R} Z"
    rim = f"M0,{R} A{R},{R} 0 0 1 {R},0 V1 A{R-1},{R-1} 0 0 0 1,{R} Z"
    turn = {"topleft": 0, "topright": 90, "bottomright": 180, "bottomleft": 270}
    pos = {"topleft": (0, 0), "topright": (R + 32, 0), "bottomright": (R + 32, R + 32), "bottomleft": (0, R + 32)}
    side = {"top": (R, 0, 32, R, f"M0,0H32V1H0Z"), "bottom": (R, R + 32, 32, R, f"M0,{R-1}H32V{R}H0Z"),
            "left": (0, R, R, 32, "M0,0H1V32H0Z"), "right": (R + 32, R, R, 32, f"M{R-1},0H{R}V32H{R-1}Z")}
    for ox, prefix in ((20, ""), (120, "mask-")):
        for n, a in turn.items():
            x, y = pos[n]
            g = f'<path d="{corner}" {"fill=%s#000%s" % (chr(34), chr(34)) if prefix else paint}/>'
            g += "" if prefix else f'<path d="{rim}" {line}/>'
            items.append(f'<g id="{prefix}{n}" transform="translate({x+ox},{y+20}) rotate({a},{R/2},{R/2})">{g}</g>')
        for n, (x, y, w, h, l) in side.items():
            g = f'<rect width="{w}" height="{h}" {"fill=%s#000%s" % (chr(34), chr(34)) if prefix else paint}/>'
            g += "" if prefix else f'<path d="{l}" {line}/>'
            items.append(f'<g id="{prefix}{n}" transform="translate({x+ox},{y+20})">{g}</g>')
        items.append(f'<rect id="{prefix}center" x="{ox+R}" y="{20+R}" width="32" height="32" {"fill=%s#000%s" % (chr(34), chr(34)) if prefix else paint}/>')
    items.append(f'<rect id="thick-center" x="240" y="36" width="32" height="32" {paint}/>')
    # Schatten: Ring um die runde Ecke, innen leer
    B = R + SH
    ring = f"M0,{B} A{B},{B} 0 0 1 {B},0 V{SH} A{R},{R} 0 0 0 {SH},{B} Z"
    clear = 'fill="#000" fill-opacity="0.004"'
    spos = {"topleft": (0, 0), "topright": (B + 32, 0), "bottomright": (B + 32, B + 32), "bottomleft": (0, B + 32)}
    for n, a in turn.items():
        x, y = spos[n]
        items.append(f'<g id="shadow-{n}" transform="translate({x+20},{y+120}) rotate({a},{B/2},{B/2})"><path d="{ring}" fill="url(#sc)"/></g>')
    for n, (x, y, a, w, h) in {"top": (B, 0, 0, 32, B), "right": (B + 32, B, 90, B, 32),
                               "bottom": (B, B + 32, 180, 32, B), "left": (0, B, 270, B, 32)}.items():
        inner = f'<rect width="32" height="{B}" {clear}/><rect width="32" height="{SH}" fill="url(#sl)"/>'
        shift = {0: "", 90: f"translate({B},0) rotate(90)", 180: f"translate(32,{B}) rotate(180)", 270: "translate(0,32) rotate(270)"}[a]
        items.append(f'<g id="shadow-{n}" transform="translate({x+20},{y+120})"><g transform="{shift}">{inner}</g></g>')
    items.append(f'<rect id="shadow-center" x="{20+B}" y="{120+B}" width="32" height="32" {clear}/>')
    k = 0
    for prefix, m in (("", 4), ("thick-", 8), ("shadow-", SH)):
        for n in ("top", "bottom", "left", "right"):
            w, h = (4, m) if n in ("top", "bottom") else (m, 4)
            items.append(f'<rect id="{prefix}hint-{n}-margin" x="{240+k*14}" y="120" width="{w}" height="{h}" fill="#f0f"/>'); k += 1
    for n in ("top", "bottom", "left", "right"):
        w, h = (4, SH) if n in ("top", "bottom") else (SH, 4)
        items.append(f'<rect id="shadow-hint-{n}-inset" x="{240+k*14}" y="120" width="{w}" height="{h}" fill="#0f0"/>'); k += 1
    stops = '<stop offset="{}" stop-color="#000" stop-opacity="0.34"/><stop offset="{}" stop-color="#000" stop-opacity="0.12"/><stop offset="1" stop-color="#000" stop-opacity="0"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="260" viewBox="0 0 480 260">
<defs><style type="text/css" id="current-color-scheme">.ColorScheme-Text{{color:#ecedfa;}}.ColorScheme-Background{{color:#1a1931;}}</style>
<radialGradient id="sc" gradientUnits="userSpaceOnUse" cx="{B}" cy="{B}" r="{B}">{stops.format(R/B, (R+SH*.4)/B)}</radialGradient>
<linearGradient id="sl" gradientUnits="userSpaceOnUse" x1="0" y1="{SH}" x2="0" y2="0">{stops.format(0, .4)}</linearGradient></defs>
''' + "\n".join(items) + "\n</svg>\n"

theme = SHARE / "plasma/desktoptheme/milkyway"
for sub, op in (("widgets", 0.58), ("translucent/widgets", 0.58), ("solid/widgets", 1), ("opaque/widgets", 1)):
    (theme / sub).mkdir(parents=True, exist_ok=True)
    (theme / sub / "panel-background.svg").write_text(panel(op))

# Bootanimation: Logo, um das ein Stern kreist
logo = (SHARE / "icons/hicolor/scalable/apps/milkyway-logo.svg").read_text()
body = logo[logo.index("<defs>"):logo.index("</svg>")]
body = body[:body.index('<circle cx="100"')]  # die zwei kleinen Sterne bewegen sich
boot = SHARE / "plymouth/themes/milkyway"
boot.mkdir(parents=True, exist_ok=True)
N = 72
for i in range(N):
    a = 360 * i / N
    dots = "".join(
        f'<circle cx="64" cy="4" r="{4.2 - j*.45:.2f}" fill="{c}" opacity="{1 - j*.16:.2f}" transform="rotate({a + off - j*7} 64 64)"/>'
        for c, off in (("#5cc8ff", 0), ("#b05cff", 180)) for j in range(6))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 140 140"><g transform="translate(64 64) scale(.8) translate(-64 -64)">{body}</g>{dots}</svg>'
    cairosvg.svg2png(svg.encode(), write_to=str(boot / f"throbber-{i+1:04d}.png"), output_width=220)
