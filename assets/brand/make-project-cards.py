#!/usr/bin/env python3
"""Selected-work cards for GitHub profile, jellykit standard."""
import html
from pathlib import Path

OUT = Path("/tmp/profile-cards/assets/cards")
OUT.mkdir(parents=True, exist_ok=True)

# slug, title, subtitle, button, pastel, motif
PROJECTS = [
 ("dead-signal", "DEAD SIGNAL", "60-second maze game", "Play", "#FADD7C", "EH"),
 ("erffanhub-post-bot", "Post Bot", "Telegram channel posts, made in Telegram", "Open", "#B8E6B8", "✈"),
 ("telegram-music-player", "Music Player", "Telegram channels become a web player", "View", "#FFD6E8", "♪"),
 ("website-erffan", "My Website", "Bilingual portfolio, synced from GitHub", "Open", "#FADD7C", "EH"),
 ("free-classroom", "Free Classroom", "Whiteboard, PDF and live voice", "Open", "#B8C6FF", "▦"),
 ("net-tester", "Net Tester", "Live ping graph and network ranking", "View", "#B8E8E8", "▂▄▆"),
 ("cheat-terminal", "Cheat Terminal", "Cheat sheets inside your terminal", "View", "#E3C6FF", ">_"),
 ("web-cheat-terminal", "Web Cheat Terminal", "Cheat sheets in the browser, no install", "Open", "#E3C6FF", ">_"),
 ("blood-test-explainer", "Blood Test Explainer", "Lab results in simple Persian", "Open", "#FFC9B8", "+"),
 ("gist-sync", "Gist Sync", "All your Gists from one folder", "View", "#B8E6B8", "⇄"),
 ("keylayoutfixer", "KeyLayoutFixer", "Persian / English layout converter", "View", "#FFE3B8", "⌨"),
 ("worker-auto-deploy", "Worker Auto Deploy", "Push to main, Workers deploy themselves", "View", "#B8C6FF", "↗"),
 ("erffanhub-bot", "Erffan Hub Bot", "Signpost to channel, group, community", "View", "#B8E6B8", "✈"),
 ("website-status-checker", "Status Checker", "Sites up or down, at a glance", "Open", "#B8E8E8", "●"),
 ("server-tester", "Server Tester", "Legacy PowerShell network tester", "View", "#FFE3B8", "▂▄▆"),
 ("network-ping-pro", "Network Ping Pro", "Legacy Python network diagnostics", "View", "#FFD6E8", "◎"),
]

for i, (slug, title, sub, btn, pastel, motif) in enumerate(PROJECTS, 1):
    t, s, m = html.escape(title), html.escape(sub), html.escape(motif)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="520" viewBox="0 0 1200 520">
  <rect width="1200" height="520" fill="#EEE9DF"/>
  <rect x="56" y="56" width="1088" height="408" rx="36" fill="#111111"/>
  <rect x="40" y="40" width="1088" height="408" rx="36" fill="#FFFDF5" stroke="#111111" stroke-width="7"/>
  <text x="90" y="118" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="26" font-weight="700" fill="#5a544a">{i:02d} / Selected work</text>
  <text x="90" y="205" font-family="'Archivo Black','Arial Black',sans-serif" font-size="58" font-weight="900" fill="#111111">{t}</text>
  <text x="90" y="268" font-family="Tahoma,sans-serif" font-size="27" font-weight="700" fill="#5a544a">{s}</text>
  <rect x="96" y="326" width="210" height="72" rx="36" fill="#111111"/>
  <rect x="90" y="320" width="210" height="72" rx="36" fill="#B8E6B8" stroke="#111111" stroke-width="5"/>
  <text x="195" y="368" text-anchor="middle" font-family="Tahoma,sans-serif" font-size="30" font-weight="800" fill="#111111">{btn} ↗</text>
  <rect x="760" y="110" width="300" height="300" rx="28" fill="#0B2E2A" stroke="#111111" stroke-width="6"/>
  <circle cx="910" cy="260" r="120" fill="{pastel}" stroke="#111111" stroke-width="5"/>
  <text x="910" y="292" text-anchor="middle" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="72" font-weight="900" fill="#111111">{m}</text>
</svg>
'''
    (OUT / f"{slug}-card.svg").write_text(svg)
    print(slug)
