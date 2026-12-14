#!/usr/bin/env python3
"""Generate dual-theme (light + dark) bento-grid SVG assets for TOXIC2006's GitHub profile."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "assets" / "profile"

THEMES = {
    "light": {
        "card": "#F5F5F7",
        "surface": "#FFFFFF",
        "border": "#E3E3E8",
        "text": "#1D1D1F",
        "body": "#424245",
        "muted": "#6E6E73",
        "blue": "#3B82F6",
        "green": "#10B981",
        "amber": "#F59E0B",
        "violet": "#8B5CF6",
        "pill_bg": "#FFFFFF",
        "pill_border": "#E3E3E8",
        "pill_text": "#1D1D1F",
        "tag_bg": "#EFF6FF",
        "tag_border": "#BFDBFE",
    },
    "dark": {
        "card": "#161B22",
        "surface": "#0D1117",
        "border": "#30363D",
        "text": "#F5F5F7",
        "body": "#D0D7DE",
        "muted": "#8B949E",
        "blue": "#60A5FA",
        "green": "#34D399",
        "amber": "#FBBF24",
        "violet": "#A78BFA",
        "pill_bg": "#0D1117",
        "pill_border": "#30363D",
        "pill_text": "#F5F5F7",
        "tag_bg": "#172554",
        "tag_border": "#1E40AF",
    },
}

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
  .up { animation: up .85s cubic-bezier(.2,.8,.2,1) both; }
  .fade { animation: fade 1.1s ease both; }
  .twinkle { animation: twinkle 3.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
  .glint { animation: glint 2.5s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
  .spin { animation: spin 14s linear infinite; transform-box: fill-box; transform-origin: center; }
  .ripple { animation: ripple 3.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }
  @keyframes up { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
  @keyframes fade { from { opacity: 0; } to { opacity: 1; } }
  @keyframes twinkle { 0%,100% { opacity: .35; transform: scale(.6) rotate(0deg); } 50% { opacity: 1; transform: scale(1) rotate(45deg); } }
  @keyframes glint { 0%,100% { opacity: .25; transform: scale(.45); } 50% { opacity: 1; transform: scale(1); } }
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


def estimate_pill_width(label: str, char_w: float = 7.6, pad_x: float = 28.0) -> float:
    return round(len(label) * char_w + pad_x, 1)


def render_pill(
    x: float,
    y: float,
    label: str,
    t: dict,
    height: float = 34.0,
    font_size: float = 13.5,
    dot_color: str | None = None,
) -> tuple[str, float]:
    extra = 14.0 if dot_color else 0.0
    w = estimate_pill_width(label, char_w=font_size * 0.56, pad_x=26.0 + extra)
    rx = height / 2.0
    parts = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{height:.1f}" '
        f'rx="{rx:.1f}" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
    ]
    text_x = x + w / 2.0
    if dot_color:
        parts.append(
            f'<circle cx="{x + 15.0:.1f}" cy="{y + height / 2.0:.1f}" r="4" fill="{dot_color}"/>'
        )
        text_x = x + 24.0 + (w - 24.0) / 2.0 - 2.0
    parts.append(
        f'<text x="{text_x:.1f}" y="{y + height / 2.0 + 4.5:.1f}" '
        f'font-size="{font_size}" font-weight="500" fill="{t["pill_text"]}" '
        f'text-anchor="middle">{escape(label)}</text>'
    )
    return "".join(parts), w


def build_hero(t: dict) -> str:
    sparkles = "".join([
        star4(72, 68, 11, t["blue"], "twinkle", 0.0),
        star4(1140, 355, 14, t["violet"], "twinkle", 0.6),
        star4(1070, 375, 8, t["amber"], "glint", 1.2),
        star4(1152, 270, 9, t["green"], "glint", 1.9),
        star4(58, 358, 9, t["green"], "glint", 0.8),
        star4(935, 76, 7, t["amber"], "glint", 1.5),
    ])

    status_label = "Open to SDE roles"
    pill_w = 166.0
    pill_x = 1184 - 44 - pill_w
    pill_y = 54

    body = f"""
    <rect x="16" y="12" width="1168" height="406" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    {sparkles}
    <g class="fade" style="animation-delay:0.05s">
      <rect x="{pill_x:.1f}" y="{pill_y}" width="{pill_w:.1f}" height="36" rx="18" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="{pill_x + 20:.1f}" cy="{pill_y + 18}" r="5" fill="{t['green']}"/>
      <circle cx="{pill_x + 20:.1f}" cy="{pill_y + 18}" r="5" fill="{t['green']}" class="ripple"/>
      <text x="{pill_x + 34:.1f}" y="{pill_y + 22.5}" font-size="13.5" font-weight="500" fill="{t['body']}">{escape(status_label)}</text>
    </g>
    <g class="up" style="animation-delay:0.08s">
      <text x="88" y="114" font-size="13" font-weight="500" fill="{t['muted']}" letter-spacing="2.8" class="mono">GITHUB.COM/TOXIC2006 · PORTFOLIO</text>
      <text x="84" y="214" font-size="74" font-weight="700" fill="{t['text']}" letter-spacing="-2.8">Hello World, I&#x27;m <tspan class="serif" font-size="80" fill="{t['blue']}">Siddharth</tspan><tspan fill="{t['blue']}">.</tspan></text>
    </g>
    <g class="up" style="animation-delay:0.22s">
      <text x="88" y="282" font-size="21" font-weight="500" fill="{t['body']}">Java Full-Stack Developer</text>
      {star4(372, 275, 8.5, t['blue'], "twinkle", 0.3)}
      <text x="394" y="282" font-size="21" font-weight="500" fill="{t['body']}">Spring Boot &amp; Microservices</text>
      {star4(706, 275, 8.5, t['amber'], "twinkle", 1.0)}
      <text x="728" y="282" font-size="21" font-weight="500" fill="{t['body']}">AI &amp; RAG Systems</text>
    </g>
    <g class="up" style="animation-delay:0.34s">
      <line x1="88" y1="332" x2="1112" y2="332" stroke="{t['border']}" stroke-width="1"/>
      <text x="88" y="370" font-size="14" font-weight="500" fill="{t['muted']}" class="mono">400+ DSA PROBLEMS  ·  56+ REPOSITORIES  ·  SPRING AI &amp; KAFKA</text>
    </g>
    """
    return svg_wrap(1200, 430, "Hello World, I'm Siddharth — Java Full-Stack Developer, Spring Boot & Microservices, AI & RAG Systems", body)


def build_dock(title: str, sub: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    body = f"""
    <rect x="2" y="2" width="216" height="60" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="24" cy="32" r="5" fill="{accent}"/>
    <text x="40" y="28" font-size="14" font-weight="600" fill="{t['text']}">{escape(title)}</text>
    <text x="40" y="46" font-size="11.5" font-weight="500" fill="{t['muted']}" class="mono">{escape(sub)}</text>
    """
    return svg_wrap(220, 64, f"{title} — {sub}", body)


def build_section(num: str, title: str, subtitle: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    title_w = len(title) * 23.5
    sub_x = 64 + title_w + 18
    body = f"""
    <g class="up">
      {star4(32, 52, 18, accent, "spin", 0.0)}
      <text x="64" y="66" font-size="42" font-weight="600" fill="{t['text']}" letter-spacing="-1.4">{escape(title)}</text>
      <text x="{sub_x:.1f}" y="66" font-size="25" fill="{t['muted']}" class="serif">{escape(subtitle)}</text>
      <text x="1182" y="62" font-size="13" font-weight="500" fill="{t['muted']}" text-anchor="end" letter-spacing="1.2" class="mono">{escape(num)} / 05</text>
      <line x1="16" y1="92" x2="1184" y2="92" stroke="{t['border']}" stroke-width="1.5"/>
      <line x1="16" y1="92" x2="104" y2="92" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
    </g>
    {star4(1070, 34, 9, t['amber'], "twinkle", 0.4)}
    {star4(1040, 64, 6, t['green'], "glint", 1.1)}
    """
    return svg_wrap(1200, 104, f"{num} — {title}, {subtitle}", body)


def build_about(t: dict) -> str:
    items = [
        ("Building", "Docmind (AI Document Intelligence) & BankEase", t["blue"]),
        ("Exploring", "Spring AI, RAG pipelines & event-driven Kafka", t["green"]),
        ("Practicing", "400+ DSA problems solved on LeetCode & GFG", t["amber"]),
        ("Open to", "Java / Full-Stack SDE roles & open-source collab", t["violet"]),
    ]
    right_rows = []
    for idx, (label, detail, color) in enumerate(items):
        y = 126 + idx * 66
        delay = 0.25 + idx * 0.08
        right_rows.append(
            f'<g class="up" style="animation-delay:{delay:.2f}s">'
            f'{star4(680, y - 5, 8.5, color, "twinkle", idx * 0.4)}'
            f'<text x="702" y="{y}" font-size="16" font-weight="600" fill="{t["text"]}">{escape(label)}</text>'
            f'<text x="702" y="{y + 23}" font-size="14.5" font-weight="400" fill="{t["body"]}">{escape(detail)}</text>'
            f'</g>'
        )

    body = f"""
    <rect x="16" y="10" width="1168" height="390" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <g class="up" style="animation-delay:0.05s">
      <text x="84" y="76" font-size="12.5" font-weight="500" fill="{t['muted']}" letter-spacing="3" class="mono">ABOUT</text>
      <text x="82" y="144" font-size="48" font-weight="600" fill="{t['text']}" letter-spacing="-1.8">I build backends that</text>
      <text x="82" y="202" font-size="48" font-weight="600" fill="{t['text']}" letter-spacing="-1.8">scale past the <tspan class="serif" fill="{t['blue']}" font-size="54">prototype.</tspan></text>
    </g>
    <g class="up" style="animation-delay:0.18s">
      <text x="84" y="256" font-size="17" font-weight="400" fill="{t['body']}">Engineering resilient Java &amp; Spring Boot microservices, responsive</text>
      <text x="84" y="282" font-size="17" font-weight="400" fill="{t['body']}">React frontends, and AI-powered RAG platforms built for production.</text>
      <text x="84" y="346" font-size="22" fill="{t['muted']}" class="serif">&#x201C;Clean architecture today saves every deploy tomorrow.&#x201D;</text>
    </g>
    <line x1="630" y1="62" x2="630" y2="348" stroke="{t['border']}" stroke-width="1.5"/>
    <text x="676" y="76" font-size="12.5" font-weight="500" fill="{t['muted']}" letter-spacing="3" class="mono up" style="animation-delay:0.20s">RIGHT NOW</text>
    {''.join(right_rows)}
    """
    return svg_wrap(1200, 410, "About: I build backends that scale past the prototype.", body)


def build_stack(t: dict) -> str:
    rows = [
        ("LANGUAGES", t["blue"], ["Java", "JavaScript", "Python", "C++", "Solidity"]),
        ("BACKEND & AI", t["green"], ["Spring Boot", "Spring AI", "Hibernate", "Microservices", "Apache Kafka", "Node.js", "Maven", "RAG"]),
        ("FRONTEND", t["amber"], ["React", "Vite", "Tailwind CSS", "Material UI", "HTML5", "CSS3"]),
        ("DATA & CLOUD", t["violet"], ["PostgreSQL", "MySQL", "MongoDB", "Redis", "Docker", "AWS", "Linux", "Grafana"]),
        ("DEV TOOLS", t["blue"], ["Git", "GitHub", "IntelliJ IDEA", "VS Code", "Postman"]),
    ]

    row_parts = []
    for r_idx, (cat, dot, items) in enumerate(rows):
        y = 58 + r_idx * 78
        row_parts.append(
            f'<text x="72" y="{y + 22}" font-size="12.5" font-weight="600" fill="{t["muted"]}" letter-spacing="2.2" class="mono">{escape(cat)}</text>'
        )
        px = 248.0
        for item in items:
            pill_svg, w = render_pill(px, y, item, t, height=34.0, font_size=13.5, dot_color=dot)
            row_parts.append(pill_svg)
            px += w + 10.0
        if r_idx < len(rows) - 1:
            row_parts.append(
                f'<line x1="72" y1="{y + 56}" x2="1128" y2="{y + 56}" stroke="{t["border"]}" stroke-width="1"/>'
            )

    body = f"""
    <rect x="16" y="12" width="1168" height="436" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <g class="up" style="animation-delay:0.08s">
      {''.join(row_parts)}
    </g>
    """
    return svg_wrap(1200, 460, "Tech stack — Java, Spring Boot, Spring AI, React, Kafka, Docker, PostgreSQL", body)


def build_featured_project(t: dict) -> str:
    pills = ["Java", "Spring Boot", "Spring AI", "Vector DB", "React", "Tailwind CSS"]
    pill_parts = []
    px = 76.0
    for item in pills:
        psvg, pw = render_pill(px, 190, item, t, height=30.0, font_size=12.5, dot_color=t["blue"])
        pill_parts.append(psvg)
        px += pw + 8.0

    body = f"""
    <rect x="16" y="10" width="1168" height="240" rx="28" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <g class="up" style="animation-delay:0.06s">
      <rect x="76" y="40" width="176" height="26" rx="13" fill="{t['tag_bg']}" stroke="{t['tag_border']}" stroke-width="1"/>
      <text x="164" y="57" font-size="11" font-weight="600" fill="{t['blue']}" text-anchor="middle" letter-spacing="1.6" class="mono">FEATURED · AI &amp; RAG</text>
      <text x="76" y="104" font-size="36" font-weight="700" fill="{t['text']}" letter-spacing="-1">Docmind</text>
      <text x="242" y="104" font-size="22" fill="{t['muted']}" class="serif">AI-Powered Document Intelligence &amp; RAG Platform</text>
      <text x="76" y="144" font-size="16" font-weight="400" fill="{t['body']}">Document ingestion, semantic vector search, and retrieval-augmented generation</text>
      <text x="76" y="168" font-size="16" font-weight="400" fill="{t['body']}">engineered for accurate, context-aware querying over enterprise documents.</text>
    </g>
    {''.join(pill_parts)}
    <g class="fade" style="animation-delay:0.20s">
      <rect x="928" y="102" width="204" height="52" rx="26" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>
      <text x="1030" y="133" font-size="14.5" font-weight="600" fill="{t['blue']}" text-anchor="middle">View Repository &#x2192;</text>
    </g>
    {star4(1118, 52, 10, t['amber'], "twinkle", 0.3)}
    """
    return svg_wrap(1200, 260, "Docmind — Featured AI & RAG Platform", body)


def build_project_card(
    tag: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
    accent_key: str,
    t: dict,
) -> str:
    accent = t[accent_key]
    pill_parts = []
    px = 42.0
    for item in pills:
        psvg, pw = render_pill(px, 214, item, t, height=30.0, font_size=12.5, dot_color=accent)
        pill_parts.append(psvg)
        px += pw + 8.0

    body = f"""
    <rect x="8" y="8" width="568" height="274" rx="26" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <g class="up" style="animation-delay:0.08s">
      <text x="42" y="54" font-size="11.5" font-weight="600" fill="{accent}" letter-spacing="1.8" class="mono">{escape(tag)}</text>
      <text x="42" y="96" font-size="30" font-weight="700" fill="{t['text']}" letter-spacing="-0.8">{escape(title)}</text>
      <text x="42" y="140" font-size="15.5" font-weight="400" fill="{t['body']}">{escape(line1)}</text>
      <text x="42" y="164" font-size="15.5" font-weight="400" fill="{t['body']}">{escape(line2)}</text>
    </g>
    {''.join(pill_parts)}
    {star4(532, 50, 9, accent, "twinkle", 0.5)}
    """
    return svg_wrap(584, 290, f"{title} — {line1} {line2}", body)


def build_more_card(title: str, sub: str, accent_key: str, t: dict) -> str:
    accent = t[accent_key]
    body = f"""
    <rect x="6" y="6" width="372" height="104" rx="22" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="38" cy="42" r="5" fill="{accent}"/>
    <text x="54" y="48" font-size="20" font-weight="600" fill="{t['text']}">{escape(title)}</text>
    <text x="38" y="78" font-size="13" font-weight="500" fill="{t['muted']}" class="mono">{escape(sub)}</text>
    """
    return svg_wrap(384, 116, f"{title} — {sub}", body)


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
    <rect x="8" y="8" width="568" height="160" rx="24" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <g class="up" style="animation-delay:0.06s">
      <text x="42" y="48" font-size="11.5" font-weight="600" fill="{accent}" letter-spacing="1.8" class="mono">{escape(eyebrow)}</text>
      <text x="42" y="86" font-size="24" font-weight="700" fill="{t['text']}" letter-spacing="-0.5">{escape(title)}</text>
      <text x="42" y="118" font-size="14.5" font-weight="400" fill="{t['body']}">{escape(line1)}</text>
      <text x="42" y="140" font-size="14.5" font-weight="400" fill="{t['body']}">{escape(line2)}</text>
    </g>
    {star4(532, 46, 8.5, accent, "twinkle", 0.4)}
    """
    return svg_wrap(584, 176, f"{title} — {line1} {line2}", body)


def build_footer(t: dict) -> str:
    pill_w = 132.0
    pill_x = 1184 - 44 - pill_w
    pill_y = 44
    body = f"""
    <rect x="16" y="12" width="1168" height="236" rx="32" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    {star4(72, 62, 10, t['blue'], "twinkle", 0.2)}
    {star4(1118, 198, 12, t['amber'], "twinkle", 0.9)}
    {star4(1062, 206, 7, t['green'], "glint", 1.5)}
    <g class="fade" style="animation-delay:0.12s">
      <rect x="{pill_x:.1f}" y="{pill_y}" width="{pill_w:.1f}" height="34" rx="17" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="{pill_x + 20:.1f}" cy="{pill_y + 17}" r="5" fill="{t['green']}"/>
      <circle cx="{pill_x + 20:.1f}" cy="{pill_y + 17}" r="5" fill="{t['green']}" class="ripple"/>
      <text x="{pill_x + 34:.1f}" y="{pill_y + 21.5}" font-size="13.5" font-weight="500" fill="{t['body']}">Inbox open</text>
    </g>
    <g class="up" style="animation-delay:0.06s">
      <text x="88" y="126" font-size="56" font-weight="700" fill="{t['text']}" letter-spacing="-2.0">Have an idea? Let&#x27;s <tspan class="serif" font-size="62" fill="{t['blue']}">connect</tspan><tspan fill="{t['blue']}">.</tspan></text>
    </g>
    <g class="up" style="animation-delay:0.20s">
      <text x="88" y="188" font-size="18" font-weight="500" fill="{t['text']}">sidraw2006@gmail.com</text>
      {star4(322, 182, 7.5, t['green'], "twinkle", 0.4)}
      <text x="342" y="188" font-size="18" font-weight="400" fill="{t['muted']}">in/siddharth-rawat</text>
      {star4(532, 182, 7.5, t['amber'], "twinkle", 1.1)}
      <text x="552" y="188" font-size="18" font-weight="400" fill="{t['muted']}">@TOXIC2006</text>
    </g>
    """
    return svg_wrap(1200, 260, "Have an idea? Let's connect — sidraw2006@gmail.com", body)


def write_pair(name: str, builder) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    light_path = OUT_DIR / f"{name}.svg"
    dark_path = OUT_DIR / f"{name}-dark.svg"
    light_path.write_text(builder(THEMES["light"]), encoding="utf-8")
    dark_path.write_text(builder(THEMES["dark"]), encoding="utf-8")


def main() -> None:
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
            "Next-gen net banking backend with IMPS/NEFT transfers,",
            "real-time Kafka events & robust fraud-protection services.",
            ["Spring Boot", "Kafka", "PostgreSQL", "React"],
            "blue",
        ),
        (
            "project-hotel",
            "DISTRIBUTED SYSTEMS",
            "Hotel Microservices",
            "Modular hotel management architecture featuring a centralized",
            "config server & resilient service-to-service REST APIs.",
            ["Java", "Spring Boot", "Microservices", "MySQL"],
            "green",
        ),
        (
            "project-springai",
            "GENAI · JAVA",
            "Spring AI Lab",
            "Integrating LLMs, structured prompt templates, and retrieval",
            "workflows directly inside Spring Boot backend services.",
            ["Java", "Spring AI", "LLMs", "RAG"],
            "violet",
        ),
        (
            "project-surveillance",
            "LIVE DEMO · REAL-TIME",
            "Surviliance01",
            "Real-time browser streaming & monitoring application",
            "exploring low-latency WebSockets and WebRTC pipelines.",
            ["JavaScript", "WebRTC", "WebSockets", "Vercel"],
            "amber",
        ),
    ]
    for fname, tag, title, l1, l2, pills, accent in projects:
        write_pair(
            fname,
            lambda t, tg=tag, ti=title, a1=l1, a2=l2, pl=pills, ac=accent: build_project_card(
                tg, ti, a1, a2, pl, ac, t
            ),
        )

    more_cards = [
        ("more-expense", "Expense Tracker", "Live Demo on Vercel ->", "blue"),
        ("more-resume", "Resume Builder", "Java Application ->", "green"),
        ("more-repos", "All 56+ Repositories", "Explore on GitHub ->", "violet"),
    ]
    for fname, title, sub, accent in more_cards:
        write_pair(fname, lambda t, ti=title, su=sub, ac=accent: build_more_card(ti, su, ac, t))

    achievements = [
        (
            "achievement-01",
            "PROBLEM SOLVING",
            "400+ DSA Problems Solved",
            "Consistent algorithmic practice across LeetCode (sidraw2006)",
            "and GeeksforGeeks (sidrawnrni) with Java.",
            "amber",
        ),
        (
            "achievement-02",
            "OPEN SOURCE & PROJECTS",
            "56+ Public Repositories",
            "Hands-on work spanning Java microservices, React apps,",
            "and AI/RAG document intelligence systems.",
            "blue",
        ),
        (
            "achievement-03",
            "GITHUB MILESTONES",
            "Pull Shark · YOLO · Quickdraw",
            "Earned GitHub profile achievement badges through active",
            "shipping, pull requests, and collaboration.",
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
