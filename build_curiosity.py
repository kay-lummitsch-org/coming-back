"""Publish "Why AI Adoption Starts With Curiosity, Not Training" (EN/DE).

The article text lives in content/curiosity-{en,de}.html because it has headings and
links. build_post makes the page shell and the homepage card from content/curiosity-*.txt
(title, deck and a plain-text copy); the article body is then swapped for the HTML. Idempotent.
"""
import html
import re
from pathlib import Path
from build_apis_sexy import build_post

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
EN = '/writing/why-ai-adoption-starts-with-curiosity/'
DE = '/de/artikel/warum-ai-adoption-mit-neugier-beginnt/'
IMAGE = 'curiosity-kitchen-table.webp'
PUBLISHED = '2026-11-29'

TITLE = {
    'en': 'Why AI Adoption Starts With Curiosity, Not Training',
    'de': 'Warum AI-Adoption mit Neugier beginnt, nicht mit Schulung',
}
DECK = {
    'en': 'A Sunday walk, a voice recorder, and a great tidy-up of how AI really gets into companies.',
    'de': 'Ein Sonntagsspaziergang, ein Diktiergerät und ein grosses Aufräumen: wie AI wirklich in Unternehmen kommt.',
}

COPY = {
    'en': dict(
        description=DECK['en'],
        alt='Kay, drawn in ink, sits at his kitchen table behind a Chromebook with an orange KLUMM. sticker. Speech bubble: Why AI Adoption Starts With Curiosity, Not Training …',
        caption='At the kitchen table where most of my thinking ends up. Photo with drawing.',
        eyebrow='ARTICLE',
        back='All posts &amp; articles',
        date=f'Published on this site: <time datetime="{PUBLISHED}">29 November 2026</time>',
        meta='Article',
        read='Read the article →',
    ),
    'de': dict(
        description=DECK['de'],
        alt='Kay, als Tuschezeichnung, sitzt an seinem Küchentisch hinter einem Chromebook mit orangem KLUMM.-Aufkleber. Sprechblase: Why AI Adoption Starts With Curiosity, Not Training …',
        caption='Am Küchentisch, wo das meiste meines Denkens landet. Foto mit Zeichnung.',
        eyebrow='ARTIKEL',
        back='Alle Posts &amp; Artikel',
        date=f'Auf dieser Website seit: <time datetime="{PUBLISHED}">29. November 2026</time>',
        meta='Artikel',
        read='Auf Deutsch lesen →',
    ),
}

NOTE = {
    'en': ('This article started as a ten-minute walk through my living room, spoken into my Plaud. '
           'Claude turned the recording into a draft. The thoughts are mine. '
           '*Affiliate link: if you buy the Plaud through it, I earn a small commission – the price stays the same for you.'),
    'de': ('Dieser Artikel begann als zehnminütiger Spaziergang durch mein Wohnzimmer, eingesprochen in meinen Plaud. '
           'Claude hat aus der Aufnahme einen Entwurf gemacht. Die Gedanken sind meine. '
           '*Affiliate-Link: Wenn du den Plaud darüber kaufst, erhalte ich eine kleine Provision – der Preis bleibt für dich gleich.'),
}

SIGN = '<div class="article-end"><span>/hugs/kay</span></div>'


def write_sources():
    """Plain-text copies in the format build_post expects: title, deck, body."""
    for lang in ('en', 'de'):
        body = (ROOT / f'content/curiosity-{lang}.html').read_text()
        blocks = [html.unescape(re.sub(r'<[^>]+>', '', b)).strip()
                  for b in re.split(r'</p>|</h2>', body) if re.sub(r'<[^>]+>', '', b).strip()]
        (ROOT / f'content/curiosity-{lang}.txt').write_text(
            TITLE[lang] + '\n\n' + DECK[lang] + '\n\n' + '\n\n'.join(blocks) + '\n')


def build():
    write_sources()
    build_post(EN, DE, IMAGE, 'curiosity', COPY, width=1445, height=1088, deck=True)
    for lang, route in [('en', EN), ('de', DE)]:
        page = OUT / route.strip('/') / 'index.html'
        s = page.read_text()
        rich = (ROOT / f'content/curiosity-{lang}.html').read_text().strip()
        note = f'<p class="archive-note">{html.escape(NOTE[lang])}</p>'
        s = re.sub(r'<div class="article-text">.*?</div>(?:<div class="article-end">.*?</div><p class="archive-note">.*?</p>)?',
                   lambda m: f'<div class="article-text">{rich}</div>{SIGN}{note}', s, count=1, flags=re.S)
        s = re.sub(r'(property="article:published_time" content=")\d{4}-\d{2}-\d{2}', rf'\g<1>{PUBLISHED}', s)
        page.write_text(s)
    print('Generated Why AI Adoption Starts With Curiosity EN/DE.')


if __name__ == '__main__':
    build()
