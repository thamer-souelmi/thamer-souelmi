"""'How I ship' — animated delivery pipeline diagram with flowing pulses."""

from __future__ import annotations

from xml.sax.saxutils import escape

from gen_common import (
    BLUE, FONT, GRAY, INDIGO, MONO, ORANGE, PINK, PURPLE, TEAL, WHITE, YELLOW,
    card_gradients, icon_inner, text_width,
)

NODES = [
    ("Code", "Git · reviews", BLUE),
    ("GitLab CI/CD", "CI/CD pipelines", INDIGO),
    ("Tests & Quality", "JUnit · SonarQube", PURPLE),
    ("Registry", "Nexus · artifacts", PINK),
    ("Infra & Docker", "Terraform · Docker", ORANGE),
    ("Monitoring", "Prometheus · Grafana", YELLOW),
]


def build_pipeline() -> str:
    W, H = 880, 234
    node_w, node_h, gap = 120, 76, 22
    pad_l = 24
    node_y = 60
    cy = node_y + node_h / 2  # 98
    xs = [pad_l + i * (node_w + gap) for i in range(len(NODES))]  # 24, 166, ... 734

    nodes_svg = []
    for i, (x, (title, sub, accent)) in enumerate(zip(xs, NODES)):
        nodes_svg.append(
            f'  <g>\n'
            f'    <rect x="{x}" y="{node_y}" width="{node_w}" height="{node_h}" rx="16" fill="#FFFFFF" fill-opacity="0.045" stroke="#FFFFFF" stroke-opacity="0.10"/>\n'
            f'    <text x="{x + 12}" y="{node_y + 20}" class="idx" fill="{accent}">{i + 1:02d}</text>\n'
            f'    <text x="{x + 12}" y="{node_y + 42}" class="node-t">{escape(title)}</text>\n'
            f'    <text x="{x + 12}" y="{node_y + 59}" class="node-s">{escape(sub)}</text>\n'
            f'  </g>'
        )
    nodes_svg = "\n".join(nodes_svg)

    connectors_svg = []
    flow_defs = []
    for i in range(len(NODES) - 1):
        x1 = xs[i] + node_w
        x2 = xs[i + 1] - 1
        flow_defs.append(f'    <path id="flow{i}" d="M {x1} {cy:g} L {x2 - 1} {cy:g}"/>')
        connectors_svg.append(
            f'  <line x1="{x1}" y1="{cy:g}" x2="{x2}" y2="{cy:g}" stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="1.5"/>\n'
            f'  <polyline points="{x2 - 4},{cy - 4:g} {x2 - 1},{cy:g} {x2 - 4},{cy + 4:g}" fill="none" stroke="#FFFFFF" stroke-opacity="0.34" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>\n'
            f'  <g>\n'
            f'    <circle r="5.5" fill="{TEAL}" opacity="0.22"/>\n'
            f'    <circle r="2.2" fill="#9BE3FF"/>\n'
            f'    <animateMotion dur="1.9s" begin="{i * 0.38:.2f}s" repeatCount="indefinite" rotate="auto">\n'
            f'      <mpath href="#flow{i}" xlink:href="#flow{i}"/>\n'
            f'    </animateMotion>\n'
            f'  </g>'
        )
    connectors_svg = "\n".join(connectors_svg)
    flow_defs = "\n".join(flow_defs)

    sparkle = icon_inner("sparkle-duotone", "#E4C6FF")
    ai_text = "MCP-powered assistants, CV analysis & AI interviews inside the products I ship."

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="pipeTitle pipeDesc">
  <title id="pipeTitle">My delivery pipeline</title>
  <desc id="pipeDesc">Code and Git reviews, GitLab CI/CD pipelines, tests and quality with JUnit and SonarQube, artifact registry with Nexus, infrastructure and containers with Terraform and Docker, monitoring with Prometheus and Grafana. AI layer: MCP-powered assistants, CV analysis and AI interviews inside the products I ship (Career, Moveo).</desc>
  <defs>
    {card_gradients("pipe")}
    <linearGradient id="aiFill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#BF5AF2" stop-opacity="0.17"/>
      <stop offset="1" stop-color="#0A84FF" stop-opacity="0.10"/>
    </linearGradient>
{flow_defs}
  </defs>
  <style>
    .eyebrow {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {GRAY}; }}
    .eyebrow-teal {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {TEAL}; fill-opacity: 0.85; }}
    .idx {{ font-family: {MONO}; font-size: 9.5px; font-weight: 600; letter-spacing: 1.2px; }}
    .node-t {{ font-family: {FONT}; font-size: 12.5px; font-weight: 700; letter-spacing: -0.05px; fill: {WHITE}; }}
    .node-s {{ font-family: {FONT}; font-size: 10px; font-weight: 500; fill: {GRAY}; }}
    .ai-label {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.5px; fill: #D8B4FE; }}
    .ai-text {{ font-family: {FONT}; font-size: 13.5px; font-weight: 500; fill: #E8E8ED; }}
    .ai-tag {{ font-family: {MONO}; font-size: 10px; font-weight: 500; letter-spacing: 1.2px; fill: {GRAY}; }}
  </style>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#pipe-bg)"/>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#pipe-gloss)"/>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="none" stroke="url(#pipe-border)" stroke-width="1.5"/>

  <text x="{pad_l}" y="38" class="eyebrow">MY DELIVERY PIPELINE</text>
  <text x="{W - pad_l}" y="38" text-anchor="end" class="eyebrow-teal">COMMIT → PRODUCTION</text>

{nodes_svg}
{connectors_svg}

  <rect x="{pad_l}" y="158" width="{W - 2 * pad_l}" height="54" rx="16" fill="url(#aiFill)" stroke="#BF5AF2" stroke-opacity="0.32" stroke-width="1"/>
  <g transform="translate(42 177) scale(0.0625)" fill="#E4C6FF">
    <animate attributeName="opacity" values="0.65;1;0.65" dur="3s" repeatCount="indefinite"/>
    {sparkle}
  </g>
  <text x="66" y="189" class="ai-label">AI LAYER</text>
  <line x1="148" y1="173" x2="148" y2="197" stroke="#FFFFFF" stroke-opacity="0.12"/>
  <text x="164" y="190" class="ai-text">{escape(ai_text)}</text>
  <text x="{W - pad_l - 8}" y="189" text-anchor="end" class="ai-tag">CAREER · MOVEO</text>
</svg>
"""
