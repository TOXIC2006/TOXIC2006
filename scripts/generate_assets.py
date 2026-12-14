#!/usr/bin/env python3
"""Generate high-contrast, dual-theme (light + dark) bento-grid SVG assets for TOXIC2006's GitHub profile."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "assets" / "profile"

THEMES = {
    "light": {
        "card": "#F5F5F7",
        "surface": "#FFFFFF",
        "border": "#D1D5DB",
        "text": "#111827",
        "body": "#374151",
        "muted": "#4B5563",
        "blue": "#2563EB",
        "green": "#059669",
        "amber": "#D97706",
        "violet": "#7C3AED",
        "pill_bg": "#FFFFFF",
        "pill_border": "#D1D5DB",
        "pill_text": "#111827",
        "tag_bg": "#EFF6FF",
        "tag_border": "#93C5FD",
    },
    "dark": {
        "card": "#161B22",
        "surface": "#0D1117",
        "border": "#30363D",
        "text": "#F9FAFB",
        "body": "#E5E7EB",
        "muted": "#9CA3AF",
        "blue": "#60A5FA",
        "green": "#34D399",
        "amber": "#FBBF24",
        "violet": "#A78BFA",
        "pill_bg": "#0D1117",
        "pill_border": "#30363D",
        "pill_text": "#F9FAFB",
        "tag_bg": "#172554",
        "tag_border": "#2563EB",
    },
}

# Note: No opacity: 0 keyframes on text/cards so GitHub's <img> renderer always shows 100% visible text.
SHARED_CSS = """
  text {
    font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Inter, Roboto, Arial, sans-serif;
    font-kerning: normal;
    text-rendering: geometricPrecision;
  }
  .mono {
    font-family: 'SF Mono', 'JetBrains Mono', Menlo, Consolas, monospace;
  }
  .serif {
    font-family: Georgia, 'Times New Roman', serif;
    font-style: italic;
    font-weight: 400;
  }
  .twinkle { animation: twinkle 3.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
  .glint { animation: glint 2.5s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
  .spin { animation: spin 14s linear infinite; transform-box: fill-box; transform-origin: center; }
  .ripple { animation: ripple 3.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }
  @keyframes twinkle { 0%,100% { opacity: .45; transform: scale(.65) rotate(0deg); } 50% { opacity: 1; transform: scale(1) rotate(45deg); } }
  @keyframes glint { 0%,100% { opacity: .35; transform: scale(.55); } 50% { opacity: 1; transform: scale(1); } }
  @keyframes spin { to { transform: rotate(360deg); } }
  @keyframes ripple { 0% { opacity: .75; transform: scale(.4); } 100% { opacity: 0; transform: scale(2.0); } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def svg_wrap(width: int, height: int, aria_label: str, body: str) -> str:
    safe_label = escape(aria_label)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{safe_label}">'
        f'<title>{safe_label}</title>'
        f'<style>{SHARED_CSS}</style>'
        f'{body}'
        f'</svg>\n'
    )


def star4(cx: float, cy: float, r: float, color: str, cls: str = "twinkle", delay: float = 0.0) -> str:
    d = f"M0,{-r:.1f} Q0,0 {r:.1f},0 Q0,0 0,{r:.1f} Q0,0 {-r:.1f},0 Q0,0 0,{-r:.1f}Z"
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        f'<path d="{d}" fill="{color}" class="{cls}" style="animation-delay:{delay:.2f}s"/>'
        f'</g>'
    )


def estimate_pill_width(label: str, font_size: float = 16.5, pad_x: float = 30.0) -> float:
    return round(len(label) * (font_size * 0.58) + pad_x, 1)


def render_pill(
    x: float,
    y: float,
    label: str,
    t: dict,
    height: float = 40.0,
    font_size: float = 17.0,
    dot_color: str | None = None,
) -> tuple[str, float]:
    extra = 16.0 if dot_color else 0.0
    w = estimate_pill_width(label, font_size=font_size, pad_x=28.0 + extra)
    rx = height / 2.0
    parts = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{height:.1f}" '
        f'rx="{rx:.1f}" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1.2"/>'
    ]
    text_x = x + w / 2.0
    if dot_color:
        parts.append(
            f'<circle cx="{x + 16.0:.1f}" cy="{y + height / 2.0:.1f}" r="4.5" fill="{dot_color}"/>'
        )
        text_x = x + 26.0 + (w - 26.0) / 2.0 - 2.0
    parts.append(
        f'<text x="{text_x:.1f}" y="{y + height / 2.0 + font_size * 0.35:.1f}" '
        f'font-size="{font_size}" font-weight="600" fill="{t["pill_text"]}" '
        f'text-anchor="middle">{escape(label)}</text>'
    )
    return "".join(parts), w


def build_hero(t: dict) -> str:
    sparkles = "".join([
        star4(58, 66, 12, t["blue"], "twinkle", 0.0),
        star4(1140, 385, 14, t["violet"], "twinkle", 0.6),
        star4(1070, 405, 8.5, t["amber"], "glint", 1.2),
        star4(1152, 290, 9.5, t["green"], "glint", 1.9),
        star4(54, 388, 9.5, t["green"], "glint", 0.8),
        star4(870, 74, 7.5, t["amber"], "glint", 1.5),
    ])

    status_label = "Open to SDE roles"
    pill_w = 206.0
    pill_x = 1184 - 44 - pill_w
    pill_y = 50

    body = f"""
    <rect x="16" y="12" width="1168" height="436" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    {sparkles}
    <g>
      <rect x="{pill_x:.1f}" y="{pill_y}" width="{pill_w:.1f}" height="44" rx="22" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>
      <circle cx="{pill_x + 22:.1f}" cy="{pill_y + 22}" r="5.5" fill="{t['green']}"/>
      <circle cx="{pill_x + 22:.1f}" cy="{pill_y + 22}" r="5.5" fill="{t['green']}" class="ripple"/>
      <text x="{pill_x + 38:.1f}" y="{pill_y + 28}" font-size="18" font-weight="600" fill="{t['text']}">{escape(status_label)}</text>
    </g>
    <g>
      <text x="80" y="114" font-size="18" font-weight="700" fill="{t['muted']}" letter-spacing="2.4" class="mono">GITHUB.COM/TOXIC2006 · PORTFOLIO</text>
      <text x="78" y="218" font-size="78" font-weight="700" fill="{t['text']}" letter-spacing="-2.6">Hello World, I&#x27;m <tspan class="serif" font-size="84" fill="{t['blue']}">Siddharth</tspan><tspan fill="{t['blue']}">.</tspan></text>
    </g>
    <g>
      <text x="80" y="294" font-size="25" font-weight="600" fill="{t['body']}">Java Full-Stack Developer</text>
      {star4(408, 286, 9.5, t['blue'], "twinkle", 0.3)}
      <text x="432" y="294" font-size="25" font-weight="600" fill="{t['body']}">Spring Boot &amp; Microservices</text>
      {star4(808, 286, 9.5, t['amber'], "twinkle", 1.0)}
      <text x="832" y="294" font-size="25" font-weight="600" fill="{t['body']}">AI &amp; RAG Systems</text>
    </g>
    <g>
      <line x1="80" y1="348" x2="1120" y2="348" stroke="{t['border']}" stroke-width="1.2"/>
      <text x="80" y="394" font-size="19" font-weight="700" fill="{t['muted']}" class="mono">400+ DSA PROBLEMS  ·  56+ REPOSITORIES  ·  SPRING AI &amp; KAFKA</text>
    </g>
    """
    return svg_wrap(1200, 460, "Hello World, I'm Siddharth — Java Full-Stack Developer, Spring Boot & Microservices, AI & RAG Systems", body)


def build_dock(title: str, sub: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    body = f"""
    <rect x="2" y="2" width="236" height="80" rx="20" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="26" cy="42" r="6" fill="{accent}"/>
    <text x="44" y="36" font-size="22" font-weight="700" fill="{t['text']}">{escape(title)}</text>
    <text x="44" y="61" font-size="15" font-weight="700" fill="{t['muted']}" class="mono">{escape(sub)}</text>
    """
    return svg_wrap(240, 84, f"{title} — {sub}", body)


def build_section(num: str, title: str, subtitle: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    title_w = len(title) * 26.5
    sub_x = 68 + title_w + 18
    body = f"""
    <g>
      {star4(34, 58, 19, accent, "spin", 0.0)}
      <text x="68" y="74" font-size="48" font-weight="700" fill="{t['text']}" letter-spacing="-1.4">{escape(title)}</text>
      <text x="{sub_x:.1f}" y="74" font-size="30" fill="{t['muted']}" class="serif">{escape(subtitle)}</text>
      <text x="1182" y="70" font-size="18" font-weight="700" fill="{t['muted']}" text-anchor="end" letter-spacing="1.2" class="mono">{escape(num)} / 05</text>
      <line x1="16" y1="104" x2="1184" y2="104" stroke="{t['border']}" stroke-width="1.5"/>
      <line x1="16" y1="104" x2="116" y2="104" stroke="{accent}" stroke-width="3.5" stroke-linecap="round"/>
    </g>
    {star4(1048, 36, 9, t['amber'], "twinkle", 0.4)}
    {star4(1018, 70, 6.5, t['green'], "glint", 1.1)}
    """
    return svg_wrap(1200, 116, f"{num} — {title}, {subtitle}", body)


def build_about(t: dict) -> str:
    items = [
        ("Building", "Docmind (AI Document Intelligence)", "& BankEase Net Banking", t["blue"]),
        ("Exploring", "Spring AI, RAG pipelines &", "event-driven Kafka microservices", t["green"]),
        ("Practicing", "400+ DSA problems solved on", "LeetCode & GeeksforGeeks", t["amber"]),
        ("Open to", "Java / Full-Stack SDE roles &", "open-source collaboration", t["violet"]),
    ]
    right_rows = []
    for idx, (label, d1, d2, color) in enumerate(items):
        y = 124 + idx * 86
        right_rows.append(
            f'<g>'
            f'{star4(664, y - 6, 9, color, "twinkle", idx * 0.4)}'
            f'<text x="686" y="{y}" font-size="22" font-weight="700" fill="{t["text"]}">{escape(label)}</text>'
            f'<text x="686" y="{y + 26}" font-size="18.5" font-weight="500" fill="{t["body"]}">{escape(d1)}</text>'
            f'<text x="686" y="{y + 50}" font-size="18.5" font-weight="500" fill="{t["body"]}">{escape(d2)}</text>'
            f'</g>'
        )

    body = f"""
    <rect x="16" y="10" width="1168" height="460" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g>
      <text x="76" y="72" font-size="17" font-weight="700" fill="{t['muted']}" letter-spacing="2.8" class="mono">ABOUT</text>
      <text x="74" y="140" font-size="50" font-weight="700" fill="{t['text']}" letter-spacing="-1.8">I build backends that</text>
      <text x="74" y="200" font-size="50" font-weight="700" fill="{t['text']}" letter-spacing="-1.8">scale past the <tspan class="serif" fill="{t['blue']}" font-size="56">prototype.</tspan></text>
    </g>
    <g>
      <text x="76" y="264" font-size="21" font-weight="500" fill="{t['body']}">Engineering resilient Java &amp; Spring Boot</text>
      <text x="76" y="294" font-size="21" font-weight="500" fill="{t['body']}">microservices, responsive React frontends,</text>
      <text x="76" y="324" font-size="21" font-weight="500" fill="{t['body']}">and AI-powered RAG platforms for production.</text>
      <text x="76" y="394" font-size="24" fill="{t['muted']}" class="serif">&#x201C;Clean architecture saves every deploy.&#x201D;</text>
    </g>
    <line x1="615" y1="58" x2="615" y2="418" stroke="{t['border']}" stroke-width="1.5"/>
    <text x="664" y="72" font-size="17" font-weight="700" fill="{t['muted']}" letter-spacing="2.8" class="mono">RIGHT NOW</text>
    {''.join(right_rows)}
    """
    return svg_wrap(1200, 480, "About: I build backends that scale past the prototype.", body)


def build_stack(t: dict) -> str:
    rows = [
        ("LANGUAGES", t["blue"], ["Java", "JavaScript", "Python", "C++", "Solidity"]),
        ("BACKEND & AI", t["green"], ["Spring Boot", "Spring AI", "Hibernate", "Microservices", "Apache Kafka", "Node.js", "Maven", "RAG"]),
        ("FRONTEND", t["amber"], ["React", "Vite", "Tailwind CSS", "Material UI", "HTML5", "CSS3"]),
        ("DATA & CLOUD", t["violet"], ["PostgreSQL", "MySQL", "MongoDB", "Redis", "Docker", "AWS", "Linux", "Grafana"]),
        ("DEV TOOLS", t["blue"], ["Git", "GitHub", "IntelliJ IDEA", "VS Code", "Postman"]),
    ]

    row_parts = []
    cur_y = 48.0
    max_x = 1136.0
    start_x = 246.0

    for r_idx, (cat, dot, items) in enumerate(rows):
        row_parts.append(
            f'<text x="56" y="{cur_y + 26:.1f}" font-size="16.5" font-weight="700" fill="{t["muted"]}" letter-spacing="1.8" class="mono">{escape(cat)}</text>'
        )
        px = start_x
        py = cur_y
        for item in items:
            pill_w = estimate_pill_width(item, font_size=17.0, pad_x=44.0)
            if px + pill_w > max_x and px > start_x:
                px = start_x
                py += 48.0
            pill_svg, w = render_pill(px, py, item, t, height=40.0, font_size=17.0, dot_color=dot)
            row_parts.append(pill_svg)
            px += w + 10.0

        row_bottom = py + 40.0
        if r_idx < len(rows) - 1:
            sep_y = row_bottom + 16.0
            row_parts.append(
                f'<line x1="56" y1="{sep_y:.1f}" x2="1144" y2="{sep_y:.1f}" stroke="{t["border"]}" stroke-width="1.2"/>'
            )
            cur_y = sep_y + 18.0
        else:
            cur_y = row_bottom

    total_h = int(cur_y + 46)
    body = f"""
    <rect x="16" y="12" width="1168" height="{total_h - 24}" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g>{''.join(row_parts)}</g>
    """
    return svg_wrap(1200, total_h, "Tech stack — Java, Spring Boot, Spring AI, React, Kafka, Docker, PostgreSQL", body)


def build_featured_project(t: dict) -> str:
    pills = ["Java", "Spring Boot", "Spring AI", "Vector DB", "React", "Tailwind CSS"]
    pill_parts = []
    px = 68.0
    for item in pills:
        psvg, pw = render_pill(px, 224, item, t, height=36.0, font_size=16.5, dot_color=t["blue"])
        pill_parts.append(psvg)
        px += pw + 10.0

    body = f"""
    <rect x="16" y="10" width="1168" height="290" rx="28" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g>
      <rect x="68" y="38" width="218" height="32" rx="16" fill="{t['tag_bg']}" stroke="{t['tag_border']}" stroke-width="1.2"/>
      <text x="177" y="59" font-size="15" font-weight="700" fill="{t['blue']}" text-anchor="middle" letter-spacing="1.4" class="mono">FEATURED · AI &amp; RAG</text>
      <text x="68" y="114" font-size="44" font-weight="700" fill="{t['text']}" letter-spacing="-1">Docmind</text>
      <text x="272" y="114" font-size="25" fill="{t['muted']}" class="serif">AI-Powered Document Intelligence &amp; RAG Platform</text>
      <text x="68" y="158" font-size="21" font-weight="500" fill="{t['body']}">Document ingestion, semantic vector search, and retrieval-augmented</text>
      <text x="68" y="188" font-size="21" font-weight="500" fill="{t['body']}">generation engineered for accurate querying over enterprise docs.</text>
    </g>
    {''.join(pill_parts)}
    <g>
      <rect x="936" y="120" width="204" height="58" rx="29" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.4"/>
      <text x="1038" y="155" font-size="18.5" font-weight="700" fill="{t['blue']}" text-anchor="middle">View Repo &#x2197;</text>
    </g>
    {star4(1124, 52, 10, t['amber'], "twinkle", 0.3)}
    """
    return svg_wrap(1200, 310, "Docmind — Featured AI & RAG Platform", body)


def build_project_card(
    tag: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
    link_label: str,
    accent_key: str,
    t: dict,
) -> str:
    accent = t[accent_key]
    pill_parts = []
    px = 36.0
    for item in pills:
        psvg, pw = render_pill(px, 210, item, t, height=34.0, font_size=15.5, dot_color=accent)
        pill_parts.append(psvg)
        px += pw + 8.0

    body = f"""
    <rect x="8" y="8" width="568" height="334" rx="26" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g>
      <text x="36" y="54" font-size="16" font-weight="700" fill="{accent}" letter-spacing="1.4" class="mono">{escape(tag)}</text>
      <text x="36" y="102" font-size="36" font-weight="700" fill="{t['text']}" letter-spacing="-0.8">{escape(title)}</text>
      <text x="36" y="148" font-size="20" font-weight="500" fill="{t['body']}">{escape(line1)}</text>
      <text x="36" y="178" font-size="20" font-weight="500" fill="{t['body']}">{escape(line2)}</text>
    </g>
    {''.join(pill_parts)}
    <line x1="36" y1="268" x2="548" y2="268" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="36" y="306" font-size="16" font-weight="700" fill="{accent}" class="mono">{escape(link_label)}</text>
    {star4(532, 50, 9.5, accent, "twinkle", 0.5)}
    """
    return svg_wrap(584, 350, f"{title} — {line1} {line2}", body)


def build_more_card(title: str, sub: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    body = f"""
    <rect x="6" y="6" width="372" height="132" rx="22" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="34" cy="48" r="6" fill="{accent}"/>
    <text x="52" y="56" font-size="24" font-weight="700" fill="{t['text']}">{escape(title)}</text>
    <text x="34" y="98" font-size="15.5" font-weight="700" fill="{accent}" class="mono">{escape(sub)}</text>
    """
    return svg_wrap(384, 144, f"{title} — {sub}", body)


def build_achievement_card(
    eyebrow: str,
    title: str,
    line1: str,
    line2: str,
    accent_key: str,
    t: dict,
) -> str:
    accent = t[accent_key]
    body = f"""
    <rect x="8" y="8" width="568" height="204" rx="24" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    <g>
      <text x="36" y="50" font-size="15.5" font-weight="700" fill="{accent}" letter-spacing="1.4" class="mono">{escape(eyebrow)}</text>
      <text x="36" y="94" font-size="29" font-weight="700" fill="{t['text']}" letter-spacing="-0.5">{escape(title)}</text>
      <text x="36" y="138" font-size="19" font-weight="500" fill="{t['body']}">{escape(line1)}</text>
      <text x="36" y="168" font-size="19" font-weight="500" fill="{t['body']}">{escape(line2)}</text>
    </g>
    {star4(532, 48, 9, accent, "twinkle", 0.4)}
    """
    return svg_wrap(584, 220, f"{title} — {line1} {line2}", body)


def build_footer(t: dict) -> str:
    pill_w = 164.0
    pill_x = 1184 - 44 - pill_w
    pill_y = 44
    body = f"""
    <rect x="16" y="12" width="1168" height="266" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
    {star4(72, 62, 10, t['blue'], "twinkle", 0.2)}
    {star4(1118, 224, 12, t['amber'], "twinkle", 0.9)}
    {star4(1062, 232, 7.5, t['green'], "glint", 1.5)}
    <g>
      <rect x="{pill_x:.1f}" y="{pill_y}" width="{pill_w:.1f}" height="42" rx="21" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>
      <circle cx="{pill_x + 22:.1f}" cy="{pill_y + 21}" r="5.5" fill="{t['green']}"/>
      <circle cx="{pill_x + 22:.1f}" cy="{pill_y + 21}" r="5.5" fill="{t['green']}" class="ripple"/>
      <text x="{pill_x + 38:.1f}" y="{pill_y + 27}" font-size="18" font-weight="600" fill="{t['text']}">Inbox open</text>
    </g>
    <g>
      <text x="80" y="138" font-size="60" font-weight="700" fill="{t['text']}" letter-spacing="-2.0">Have an idea? Let&#x27;s <tspan class="serif" font-size="66" fill="{t['blue']}">connect</tspan><tspan fill="{t['blue']}">.</tspan></text>
    </g>
    <g>
      <text x="80" y="212" font-size="23" font-weight="600" fill="{t['text']}">sidraw2006@gmail.com</text>
      {star4(378, 204, 8.5, t['green'], "twinkle", 0.4)}
      <text x="400" y="212" font-size="23" font-weight="500" fill="{t['muted']}">in/siddharth-rawat</text>
      {star4(646, 204, 8.5, t['amber'], "twinkle", 1.1)}
      <text x="668" y="212" font-size="23" font-weight="500" fill="{t['muted']}">@TOXIC2006</text>
    </g>
    """
    return svg_wrap(1200, 290, "Have an idea? Let's connect — sidraw2006@gmail.com", body)


def write_pair(name: str, builder) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    light_path = OUT_DIR / f"{name}.svg"
    dark_path = OUT_DIR / f"{name}-dark.svg"
    light_path.write_text(builder(THEMES["light"]), encoding="utf-8")
    dark_path.write_text(builder(THEMES["dark"]), encoding="utf-8")


def main() -> None:
    if OUT_DIR.exists():
        for old in OUT_DIR.glob("*.svg"):
            old.unlink()

    write_pair("hero", build_hero)

    docks = [
        ("dock-linkedin", "LinkedIn", "siddharth-rawat", "blue"),
        ("dock-leetcode", "LeetCode", "400+ DSA", "amber"),
        ("dock-gfg", "GeeksforGeeks", "sidrawnrni", "green"),
        ("dock-email", "Email", "sidraw2006", "violet"),
        ("dock-github", "GitHub", "@TOXIC2006", "blue"),
    ]
    for fname, title, sub, accent in docks:
        write_pair(fname, lambda t, ti=title, su=sub, ac=accent: build_dock(ti, su, ac, t))

    sections = [
        ("section-01", "01", "About", "the short version", "blue"),
        ("section-02", "02", "Tech stack", "tools & craft", "green"),
        ("section-03", "03", "Projects", "selected work", "amber"),
        ("section-04", "04", "Achievements", "milestones & coding", "violet"),
        ("section-05", "05", "Commit graph", "activity & stats", "blue"),
    ]
    for fname, num, title, sub, accent in sections:
        write_pair(fname, lambda t, n=num, ti=title, su=sub, ac=accent: build_section(n, ti, su, ac, t))

    write_pair("about", build_about)
    write_pair("stack", build_stack)
    write_pair("project-docmind", build_featured_project)

    projects = [
        (
            "project-bankease",
            "MICROSERVICES · FINTECH",
            "BankEase",
            "Net banking backend with IMPS/NEFT transfers,",
            "real-time Kafka events & fraud protection.",
            ["Spring Boot", "Kafka", "PostgreSQL", "React"],
            "github.com/TOXIC2006/Banking-backend ↗",
            "blue",
        ),
        (
            "project-hotel",
            "DISTRIBUTED SYSTEMS",
            "Hotel Microservices",
            "Modular hotel management with centralized",
            "config server & resilient REST APIs.",
            ["Java", "Spring Boot", "Microservices", "MySQL"],
            "github.com/TOXIC2006/microservices-Hotel ↗",
            "green",
        ),
        (
            "project-springai",
            "GENAI · JAVA",
            "Spring AI Lab",
            "Integrating LLMs, structured prompts, and RAG",
            "workflows directly in Spring Boot services.",
            ["Java", "Spring AI", "LLMs", "RAG"],
            "github.com/TOXIC2006/-Spring-AI ↗",
            "violet",
        ),
        (
            "project-surveillance",
            "LIVE DEMO · REAL-TIME",
            "Surviliance01",
            "Real-time browser streaming & monitoring app",
            "using low-latency WebSockets and WebRTC.",
            ["JavaScript", "WebRTC", "WebSockets", "Vercel"],
            "Live: surviliance01.vercel.app ↗",
            "amber",
        ),
    ]
    for fname, tag, title, l1, l2, pills, link_label, accent in projects:
        write_pair(
            fname,
            lambda t, tg=tag, ti=title, a1=l1, a2=l2, pl=pills, ll=link_label, ac=accent: build_project_card(
                tg, ti, a1, a2, pl, ll, ac, t
            ),
        )

    more_cards = [
        ("more-expense", "Expense Tracker", "exapnse-tracker.vercel.app ↗", "blue"),
        ("more-sevak", "Sevak", "sevak-brown.vercel.app ↗", "green"),
        ("more-repos", "All 56+ Repos", "github.com/TOXIC2006 ↗", "violet"),
    ]
    for fname, title, sub, accent in more_cards:
        write_pair(fname, lambda t, ti=title, su=sub, ac=accent: build_more_card(ti, su, ac, t))

    achievements = [
        (
            "achievement-01",
            "PROBLEM SOLVING",
            "400+ DSA Problems Solved",
            "Consistent algorithmic practice across LeetCode",
            "(sidraw2006) & GeeksforGeeks (sidrawnrni) in Java.",
            "amber",
        ),
        (
            "achievement-02",
            "OPEN SOURCE & PROJECTS",
            "56+ Public Repositories",
            "Hands-on work spanning Java microservices,",
            "React apps, and AI/RAG intelligence systems.",
            "blue",
        ),
        (
            "achievement-03",
            "GITHUB MILESTONES",
            "Pull Shark · YOLO · Quickdraw",
            "Earned GitHub profile achievement badges through",
            "active shipping, pull requests, and collaboration.",
            "green",
        ),
        (
            "achievement-04",
            "ENGINEERING FOCUS",
            "Microservices & Spring AI",
            "Designing event-driven Kafka backends, Dockerized",
            "services, and production-ready RAG pipelines.",
            "violet",
        ),
    ]
    for fname, eyebrow, title, l1, l2, accent in achievements:
        write_pair(
            fname,
            lambda t, eb=eyebrow, ti=title, a1=l1, a2=l2, ac=accent: build_achievement_card(
                eb, ti, a1, a2, ac, t
            ),
        )

    write_pair("footer", build_footer)
    count = len(list(OUT_DIR.glob("*.svg")))
    print(f"Generated {count} SVG files in {OUT_DIR}")


if __name__ == "__main__":
    main()
