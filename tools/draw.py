"""Draws the Aide-studio profile art. Usage: gen.py OUT_DIR [--static]"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
STATIC = "--static" in sys.argv
OUT.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
GREEN, PAPER, SUNKEN, INK, QUIET, FAINT, LINE, WASH = (
    "#0E4D3A", "#FAF9F5", "#F0EEE6", "#1C1C1A", "#5F5E58", "#A8A69C", "#E3E1D9", "#E7F0EC")


def mark(fill, check, x=0, y=0, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="3" y="4" width="42" height="32" rx="12" fill="{fill}"/>'
            f'<path d="M13 33 L13 43.5 L25 34 Z" fill="{fill}" stroke="{fill}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<polyline points="15,20.5 21.5,27 33,14.5" fill="none" stroke="{check}" stroke-width="4.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></g>')


ANIM = """
    .bubble{animation:bubble 14s infinite}
    .dots{animation:dots 14s infinite}
    .dots circle{animation:hop 1s infinite}
    .dots circle:nth-child(2){animation-delay:.15s}
    .dots circle:nth-child(3){animation-delay:.3s}
    .line{animation:line 14s infinite}
    .card{animation:card 14s infinite}
    .book{animation:book 14s infinite;transform-box:fill-box;transform-origin:center}
    .booked{animation:booked 14s infinite}
    .glow{animation:glow 7s ease-in-out infinite alternate}
    @keyframes bubble{0%,3%{opacity:0;transform:translateY(10px)}8%,93%{opacity:1;transform:none}98%,100%{opacity:0}}
    @keyframes dots{0%,12%{opacity:0}14%,24%{opacity:1}26%,100%{opacity:0}}
    @keyframes hop{0%,60%,100%{transform:none}30%{transform:translateY(-4px)}}
    @keyframes line{0%,26%{opacity:0;transform:translateY(8px)}31%,93%{opacity:1;transform:none}98%,100%{opacity:0}}
    @keyframes card{0%,35%{opacity:0;transform:translateY(12px)}41%,93%{opacity:1;transform:none}98%,100%{opacity:0}}
    @keyframes book{0%,57%{opacity:1;transform:none}59.5%{opacity:1;transform:scale(.97)}61%{opacity:1;transform:none}
      63%,100%{opacity:0}}
    @keyframes booked{0%,61%{opacity:0}65%,100%{opacity:1}}
    @keyframes glow{from{opacity:.75}to{opacity:1}}
    @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def hero():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="1200" height="480" role="img"
  aria-label="Aide. A chat that books. Say the job. See the price. A Pro comes." font-family="{FONT}">
  <defs>
    <clipPath id="frame"><rect width="1200" height="480" rx="32"/></clipPath>
    <linearGradient id="field" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#126049"/><stop offset="1" stop-color="#0A3B2D"/>
    </linearGradient>
    <radialGradient id="glow" cx="922" cy="250" r="520" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#2A9170" stop-opacity=".6"/><stop offset="1" stop-color="#2A9170" stop-opacity="0"/>
    </radialGradient>
    <style>
    .dots{{opacity:0}} .book{{opacity:0}}{"" if STATIC else ANIM}</style>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="1200" height="480" fill="url(#field)"/>
    <rect class="glow" width="1200" height="480" fill="url(#glow)"/>
    <g fill="none" stroke="#FFFFFF" stroke-opacity=".06" stroke-width="1.5">
      <circle cx="922" cy="300" r="270"/><circle cx="922" cy="300" r="360"/><circle cx="922" cy="300" r="450"/>
    </g>

    {mark(PAPER, GREEN, 72, 60)}
    <text x="132" y="95" font-size="28" font-weight="700" fill="{PAPER}" letter-spacing="-.4">Aide</text>
    <text font-size="82" font-weight="700" fill="{PAPER}" letter-spacing="-2.6">
      <tspan x="68" y="234">A chat</tspan>
      <tspan x="68" y="320">that <tspan fill="#9FE3C6">books.</tspan></tspan>
    </text>
    <text x="72" y="376" font-size="24" fill="#D3E8DF">Say the job. See the price. A Pro comes.</text>
    <text x="72" y="424" font-size="14.5" fill="#8FC4B0" letter-spacing=".3">Home repairs  ·  iPhone  ·  English and Spanish</text>

    <g transform="translate(716 44)">
      <rect x="-9" y="-9" width="430" height="520" rx="46" fill="#072A20" fill-opacity=".55"/>
      <rect width="412" height="500" rx="38" fill="{PAPER}"/>
      <text x="24" y="43" font-size="13.5" font-weight="600" fill="{GREEN}">New chat</text>
      <text x="206" y="44" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">Aide</text>
      <line x1="0" y1="64" x2="412" y2="64" stroke="{LINE}"/>

      <g class="bubble">
        <rect x="118" y="82" width="274" height="70" rx="22" fill="{SUNKEN}"/>
        <text font-size="15" fill="{INK}">
          <tspan x="138" y="111">The ceiling fan in our bedroom</tspan>
          <tspan x="138" y="133">wobbles and clicks.</tspan>
        </text>
      </g>
      <g class="dots" fill="{FAINT}">
        <circle cx="30" cy="181" r="4.5"/><circle cx="46" cy="181" r="4.5"/><circle cx="62" cy="181" r="4.5"/>
      </g>
      <text class="line" x="24" y="186" font-size="15" fill="{INK}">Ceiling fan repair, Wed at 11 am.</text>

      <g class="card">
        <rect x="20" y="206" width="372" height="212" rx="22" fill="#FFFFFF" stroke="{LINE}"/>
        <text x="40" y="239" font-size="14.5" font-weight="600" fill="{INK}">An electrical Pro, open then</text>
        <text x="40" y="259" font-size="13" fill="{QUIET}">Ceiling fan repair</text>
        <text x="40" y="302" font-size="36" font-weight="700" fill="{GREEN}" letter-spacing="-.8">$120.00<tspan
          font-size="17" font-weight="600" fill="{QUIET}" letter-spacing="0" dx="8">at most</tspan></text>
        <text x="40" y="326" font-size="12.5" fill="{QUIET}">You see the price before you say yes.</text>
        <g class="booked">
          <rect x="36" y="346" width="340" height="52" rx="18" fill="{WASH}"/>
          <polyline points="96,372 102,378 113,365" fill="none" stroke="{GREEN}" stroke-width="2.8"
            stroke-linecap="round" stroke-linejoin="round"/>
          <text x="123" y="377.5" font-size="15" font-weight="600" fill="{GREEN}">Booked. Held, not charged.</text>
        </g>
        <g class="book">
          <rect x="36" y="346" width="340" height="52" rx="18" fill="{GREEN}"/>
          <text x="206" y="378" font-size="16" font-weight="600" fill="#FFFFFF" text-anchor="middle">Book Wed, 11 am</text>
        </g>
      </g>
    </g>
  </g>
</svg>
'''


THEMES = {
    "light": dict(card=PAPER, stroke=LINE, ink=INK, quiet=QUIET, accent=GREEN, wash=WASH, on="#FFFFFF"),
    "dark": dict(card="#101915", stroke="#25352E", ink="#F2F0E9", quiet="#A3ADA7", accent="#74CFA9", wash="#173026",
                 on="#0B1A14"),
}

STEPS = [
    ("Say it", ["Any job, in your own words.", "Add photos if it helps."]),
    ("See the price", ["Before you say yes.", "Every time."]),
    ("Book in one tap", ["The most it can cost is held", "on your card, not charged."]),
    ("Pay when it's done", ["Pay for the work that was done.", "The rest of the hold goes back."]),
]


def flow(t):
    w, gap, h = 276, 32, 216
    parts = []
    for i, (title, lines) in enumerate(STEPS):
        x = i * (w + gap)
        parts.append(
            f'<g transform="translate({x} 2)">'
            f'<rect x="1" width="{w - 2}" height="{h}" rx="24" fill="{t["card"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>'
            f'<circle cx="46" cy="50" r="20" fill="{t["wash"]}"/>'
            f'<text x="46" y="56.5" font-size="18" font-weight="700" fill="{t["accent"]}" text-anchor="middle">{i + 1}</text>'
            f'<text x="26" y="116" font-size="22" font-weight="700" fill="{t["ink"]}" letter-spacing="-.3">{title}</text>'
            + "".join(f'<text x="26" y="{150 + 23 * n}" font-size="14.5" fill="{t["quiet"]}">{ln}</text>'
                      for n, ln in enumerate(lines)) + '</g>')
        if i < 3:
            cx = x + w + gap / 2
            parts.append(f'<polyline points="{cx - 4},{h / 2 - 7} {cx + 4},{h / 2 + 2} {cx - 4},{h / 2 + 11}" fill="none" '
                         f'stroke="{t["accent"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    label = "How Aide works: " + " ".join(f"{i + 1}. {s[0]}: {' '.join(s[1])}" for i, s in enumerate(STEPS))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h + 4}" width="1200" height="{h + 4}" role="img" '
            f'aria-label="{label}" font-family="{FONT}">\n' + "\n".join(parts) + "\n</svg>\n")


RULES = [
    ("Money moves exactly once", "And it is recorded both ways."),
    ("The price comes from code", "Never from a model's words."),
    ("No booking when the model is down", "Your words are kept. You are told when it is back."),
    ("A record of your yes", "Exactly what you agreed to, stored."),
]


def rules(t):
    w, gap, h = 584, 32, 104
    parts = []
    for i, (title, sub) in enumerate(RULES):
        x, y = (i % 2) * (w + gap), 2 + (i // 2) * (h + 24)
        parts.append(
            f'<g transform="translate({x} {y})">'
            f'<rect x="1" width="{w - 2}" height="{h}" rx="24" fill="{t["card"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>'
            f'<circle cx="52" cy="52" r="22" fill="{t["accent"]}"/>'
            f'<polyline points="42,52.5 49,59.5 62.5,45" fill="none" stroke="{t["on"]}" stroke-width="3.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="94" y="47" font-size="20" font-weight="700" fill="{t["ink"]}" letter-spacing="-.2">{title}</text>'
            f'<text x="94" y="73" font-size="15" fill="{t["quiet"]}">{sub}</text></g>')
    total = 2 * h + 24 + 4
    label = "Four things Aide never cuts: " + " ".join(f"{a}. {b}" for a, b in RULES)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {total}" width="1200" height="{total}" role="img" '
            f'aria-label="{label}" font-family="{FONT}">\n' + "\n".join(parts) + "\n</svg>\n")


def avatar():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
            f'<rect width="512" height="512" fill="{GREEN}"/>{mark(PAPER, GREEN, 112, 116, 6)}</svg>\n')


(OUT / "hero.svg").write_text(hero())
for name, t in THEMES.items():
    (OUT / f"flow-{name}.svg").write_text(flow(t))
    (OUT / f"rules-{name}.svg").write_text(rules(t))
(OUT / "avatar.svg").write_text(avatar())
print("wrote", sorted(p.name for p in OUT.iterdir()))
