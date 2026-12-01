#!/usr/bin/env python3
"""Generates the per-page markdown the agent view serves (agent/*.md) from the pages in index.html.
Run from the repo root:  python3 scripts/gen_agent_md.py
Pages that are iframes (Pantry, brOS, Takeout Fixer, Lexi, InfoStud) and the Work list are written by hand below."""
import re, html, os
from html.parser import HTMLParser

SRC = open('index.html', encoding='utf-8').read()
SITE = 'https://www.ugopossenti.com'

# page id -> (slug, route)
PAGES = {
  'page-about': ('about', '/about'),
  'page-esa': ('esa', '/esa'),
  'page-register': ('register', '/register'),
  'page-dashboard': ('dashboard', '/dashboard'),
  'page-designsystem': ('design-system', '/designsystem'),
  'page-config-battle': ('config-battle', '/ideas/config-battle'),
  'page-streambuddy': ('streambuddy', '/ideas/streambuddy'),
  'page-gardencare': ('gardencare', '/ideas/gardencare'),
  'page-subscriptions': ('subscriptions', '/ideas/subscriptions'),
}
ROUTE_SLUG = {'/ideas': 'ideas', '/': None, '/work': 'work', '/ideas/pantry': 'pantry', '/ideas/bros': 'bros', '/ideas/google-takeout-fixer': 'takeout-fixer',
              '/ideas/lexi': 'lexi', '/ideas/infostud': 'infostud'}
for pid, (slug, route) in PAGES.items(): ROUTE_SLUG[route] = slug

def internal(href):
    """#/ideas/x -> /agent/x.md ; other hashes -> /agent.md"""
    m = re.match(r'^#(/[^#]*)(#.*)?$', href)
    if not m: return None
    route = m.group(1).rstrip('/') or '/'
    if m.group(2) == '#design': route = '/work'
    slug = ROUTE_SLUG.get(route)
    if route == '/': return '/agent.md'
    return '/agent/%s.md' % slug if slug else '/agent.md'

class MD(HTMLParser):
    SKIP = {'script', 'style', 'svg', 'button', 'nav', 'noscript', 'iframe'}
    BLOCK = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'div', 'section', 'header', 'ul', 'ol', 'figure', 'figcaption', 'tr', 'article', 'blockquote'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.cur, self.skip, self.stack, self.href, self.meta = [], '', 0, [], None, None
        self.lists, self.imgs = [], 0
    def flush(self, prefix=''):
        t = re.sub(r'\s+', ' ', self.cur).strip()
        self.cur = ''
        if t: self.out.append(prefix + t)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = a.get('class', '')
        if tag in self.SKIP or 'section-label' in cls or 'crumbs' in cls or a.get('aria-hidden') == 'true':
            self.skip += 1; self.stack.append((tag, True)); return
        self.stack.append((tag, False))
        if self.skip: return
        if tag in ('h1', 'h2', 'h3', 'h4'): self.flush(); self.cur = ''
        elif tag in ('ul', 'ol'): self.flush(); self.lists.append([tag, 0])
        elif tag == 'li': self.flush(); self.cur = ''
        elif tag in self.BLOCK:
            if 'case-meta-item' in cls: self.flush(); self.meta = []
            else: self.flush()
        elif tag == 'a' and a.get('href'):
            h = a['href']; self.href = internal(h) or h
            if h.startswith('#') and not internal(h): self.href = None
            if h.startswith('/') and not h.startswith('//'): self.href = SITE + h
            if self.href: self.cur += '['
        elif tag in ('strong', 'b'): self.cur += '**'
        elif tag == 'br': self.cur += ' '
    def handle_endtag(self, tag):
        if not self.stack: return
        # pop to matching tag
        while self.stack:
            t, sk = self.stack.pop()
            if sk: self.skip -= 1
            if t == tag: break
        if self.skip: return
        if tag in ('h1', 'h2', 'h3', 'h4'):
            lvl = {'h1': '# ', 'h2': '## ', 'h3': '### ', 'h4': '#### '}[tag]; self.flush(lvl)
        elif tag == 'li':
            l = self.lists[-1] if self.lists else ['ul', 0]
            if l[0] == 'ol': l[1] += 1; self.flush('%d. ' % l[1])
            else: self.flush('- ')
        elif tag in ('ul', 'ol'):
            if self.lists: self.lists.pop()
            self.flush()
        elif tag == 'a' and self.href:
            self.cur += '](%s)' % self.href; self.href = None
        elif tag in ('strong', 'b'): self.cur += '**'
        elif tag in self.BLOCK:
            if self.meta is not None and tag == 'div' and self.cur.strip() == '' and self.meta:
                pass
            self.flush()
    def handle_data(self, d):
        if not self.skip: self.cur += d

def extract(pid):
    m = re.search(r'<div id="%s"[^>]*>' % pid, SRC); start = m.end(); depth = 1; i = start
    for t in re.finditer(r'<(/?)div\b[^>]*>', SRC[start:]):
        depth += -1 if t.group(1) else 1
        if depth == 0: i = start + t.start(); break
    return SRC[start:i]

def convert(pid, slug, route):
    p = MD(); p.feed(extract(pid)); p.flush()
    lines = [l for l in p.out]
    # fold the "label" + "value" pairs of the meta grids
    folded, i = [], 0
    while i < len(lines):
        if i + 1 < len(lines) and lines[i] in ('Event', 'Format', 'Platform', 'Result', 'Type', 'Focus', 'Tools', 'Role', 'My Role', 'Duration', 'Collaborators', 'Timeline', 'Team'):
            folded.append('- %s: %s' % (lines[i], lines[i + 1])); i += 2
        else: folded.append(lines[i]); i += 1
    body = []
    for l in folded:
        if l.startswith(('# ', '## ', '### ', '#### ')) and body and body[-1] != '': body.append('')
        body.append(l)
        if l.startswith('#'): body.append('')
    txt = '\n'.join(body)
    txt = re.sub(r'\n{3,}', '\n\n', txt).strip()
    footer = '\n\nPage: %s/#%s\nIndex: [the whole site](/agent.md)\n' % (SITE, route)
    return txt + footer

HAND = {
 'ideas': '''# Side projects

Things I build on my own time, newest first.

## 2026

- [brOS](/agent/bros.md): macOS, open source. A Mac browser that treats open tabs like files in a Finder window.
- [Google Photos Takeout Fixer](/agent/takeout-fixer.md): macOS and Linux, open source. Migrates 50,000+ family photos into Immich with their real dates and locations.
- [Pantry](/agent/pantry.md): iOS. A grocery list that remembers what you paid and where. Not on the App Store yet.

## 2025

- Money Wallet App: iOS. My own money app, abandoned; I now use Expensa.
- Immich Photo Server: Raspberry Pi, 2025 to 2026. A self-hosted Google Photos alternative for 50,000+ family photos.

## 2024

- [Koffeeg at ConfigBattle](/agent/config-battle.md): iOS prototype, team challenge. A coffee finder for the halls of Config. We won.

## 2023

- [GardenCare](/agent/gardencare.md): flows and wireframes for a plant care app.
- [StreamBuddy](/agent/streambuddy.md): iOS app concept to discover trending games and jump into a live stream.
- [NextOn and Drivee](/agent/subscriptions.md): subscription screens for two fictional services.

## 2017 and 2014

- [Infostud App](/agent/infostud.md): open source Android app, released to 120,000 Sapienza students.
- [Lexi Vocabulary App](/agent/lexi.md): iOS game, no longer active.

Page: https://www.ugopossenti.com/#/ideas
Index: [the whole site](/agent.md)
''',
 'work': '''# Selected work

Case studies from my work at Treedom and Ars Digitalia.

- [ESA Satellite Tree Monitoring System](/agent/esa.md): web and mobile, June 2025 to present. Satellite data made readable for non-technical users across Ecuador and Madagascar.
- [Digital School Register](/agent/register.md): iOS, Android and web, 2021. 95% adoption among 3,000+ teachers.
- [Treedom B2B Dashboard](/agent/dashboard.md): web platform, 2024 to present. Retention up 40%, EUR 2M in new opportunities.
- [Treedom Design System](/agent/design-system.md): Figma and Storybook, 2021 to present. 30% less development time.

Side projects: [see the list](/agent/ideas.md)
''',
 'pantry': '''# Pantry

iOS, 2026 to present. A grocery list that remembers what you paid and where, so the cheapest store is one glance away. Local-first, built in SwiftUI and SwiftData.

- Site: https://www.ugopossenti.com/pantry/
- Not on the App Store yet.

Back to [side projects](/agent/ideas.md)
''',
 'bros': '''# brOS

macOS, open source, 2026 to present. A Mac browser that treats open tabs like files in a Finder window. A fork of Search with an Inbox, nested folders, due dates and snapshot views, all driven from the keyboard.

- Site: https://www.ugopossenti.com/bros/

Back to [side projects](/agent/ideas.md)
''',
 'takeout-fixer': '''# Google Photos Takeout Fixer

macOS and Linux, open source, 2026 to present. Migrates 50,000+ family photos into Immich without losing their real dates and locations, by reading Google Takeout's JSON sidecars and writing the metadata back with exiftool.

- Site: https://www.ugopossenti.com/takeout-fixer/

Back to [side projects](/agent/ideas.md)
''',
 'lexi': '''# Lexi

iOS game, 2014, no longer active. Throw a noun to the corner that matches its gender and number. Archive page rebuilt in 2026 with a playable demo; available in English and Italian.

- Page: https://www.ugopossenti.com/lexi/

Back to [side projects](/agent/ideas.md)
''',
 'infostud': '''# Infostud App

Open source Android app, 2017. A Material Design redesign of the Sapienza University app, released to 120,000 students; the story continues with OpenStud, an open source client it inspired.

- Page: https://www.ugopossenti.com/infostud (available in English and Italian)

Back to [side projects](/agent/ideas.md)
''',
}

os.makedirs('agent', exist_ok=True)
for pid, (slug, route) in PAGES.items():
    open('agent/%s.md' % slug, 'w', encoding='utf-8').write(convert(pid, slug, route) + '\n')
for slug, t in HAND.items():
    open('agent/%s.md' % slug, 'w', encoding='utf-8').write(t)
print('wrote', len(PAGES) + len(HAND), 'files')
