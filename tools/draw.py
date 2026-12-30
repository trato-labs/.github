"""Draws the Trato Labs profile art. Usage: python3 tools/draw.py profile/assets"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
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


def hero():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img"
  aria-label="Trato Labs. Trato hecho. Done deal. Home repairs, booked at a price you see first. Makers of Manofiel."
  font-family="{FONT}">
  <defs>
    <clipPath id="frame"><rect width="1200" height="420" rx="32"/></clipPath>
    <linearGradient id="field" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#126049"/><stop offset="1" stop-color="#0A3B2D"/>
    </linearGradient>
    <radialGradient id="glow" cx="940" cy="210" r="520" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#2A9170" stop-opacity=".6"/><stop offset="1" stop-color="#2A9170" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="1200" height="420" fill="url(#field)"/>
    <rect width="1200" height="420" fill="url(#glow)"/>
    <g fill="none" stroke="#FFFFFF" stroke-opacity=".06" stroke-width="1.5">
      <circle cx="940" cy="230" r="250"/><circle cx="940" cy="230" r="340"/><circle cx="940" cy="230" r="430"/>
    </g>

    <circle cx="88" cy="80" r="16" fill="{PAPER}"/>
    <circle cx="108" cy="80" r="16" fill="#9FE3C6" fill-opacity=".85"/>
    <text x="140" y="90" font-size="28" font-weight="700" fill="{PAPER}" letter-spacing="-.4">Trato Labs</text>
    <text font-size="82" font-weight="700" fill="{PAPER}" letter-spacing="-2.6">
      <tspan x="68" y="208">Trato hecho.</tspan>
      <tspan x="68" y="294" fill="#9FE3C6">Done deal.</tspan>
    </text>
    <text x="72" y="346" font-size="24" fill="#D3E8DF">Home repairs, booked at a price you see first.</text>
    <text x="72" y="386" font-size="17" fill="#8FC4B0" letter-spacing=".2">Makers of Manofiel  ·  English and Spanish</text>

    <g transform="translate(772 74)">
      <rect x="-9" y="-9" width="374" height="290" rx="40" fill="#072A20" fill-opacity=".55"/>
      <rect width="356" height="272" rx="32" fill="{PAPER}"/>
      <text x="32" y="50" font-size="13" font-weight="600" fill="{QUIET}" letter-spacing="1.4">WHAT WE MAKE</text>
      {mark(GREEN, PAPER, 29, 72)}
      <text x="90" y="107" font-size="30" font-weight="700" fill="{INK}" letter-spacing="-.6">Manofiel</text>
      <text x="32" y="156" font-size="18" font-weight="600" fill="{INK}">A chat that books home repairs.</text>
      <text x="32" y="182" font-size="15" fill="{QUIET}">Say the job. See the price. A Pro comes.</text>
      <rect x="32" y="206" width="170" height="38" rx="19" fill="{WASH}"/>
      <text x="117" y="230.5" font-size="14.5" font-weight="600" fill="{GREEN}" text-anchor="middle">Coming to iPhone</text>
    </g>
  </g>
</svg>
"""


def avatar():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
            f'<rect width="512" height="512" fill="{GREEN}"/>{mark(PAPER, GREEN, 112, 116, 6)}</svg>\n')


(OUT / "hero.svg").write_text(hero())
(OUT / "avatar.svg").write_text(avatar())
print("wrote", sorted(p.name for p in OUT.iterdir()))
