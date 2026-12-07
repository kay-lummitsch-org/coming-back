"""Publish "You Can't Install a New Way of Thinking" (EN/DE).

Same pattern as build_curiosity.py: the article text lives in content/thinking-{en,de}.html,
build_post makes the page shell and the homepage card, then the body is swapped for the HTML.
The cover is the timeline graphic; the rings graphic sits inside the article. Idempotent.
"""
import html
import re
from pathlib import Path
from build_apis_sexy import build_post

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
EN = '/writing/you-cant-install-a-new-way-of-thinking/'
DE = '/de/artikel/eine-neue-denkweise-kann-man-nicht-installieren/'
IMAGE = 'thinking-leaves-the-skull-wide.webp'
PUBLISHED = '2026-12-05'

TITLE = {
    'en': 'You Can’t Install a New Way of Thinking',
    'de': 'Eine neue Denkweise kann man nicht installieren',
}
DECK = {
    'en': 'I said it on stage for years. Most people shook their heads. AI is now proving the point.',
    'de': 'Ich habe es jahrelang auf der Bühne gesagt. Die meisten schüttelten den Kopf. Jetzt liefert AI den Beweis.',
}

COPY = {
    'en': dict(
        description=DECK['en'],
        alt='Timeline “Thinking leaves the skull”: from biology over writing, the printing press, the encyclopédie, industrialisation, telegraph, radio, the computer and the Web to AI – with the steps getting closer and closer together.',
        caption='Thinking leaves the skull: biology worked in millions of years, AI moves in months.',
        eyebrow='ARTICLE',
        back='All posts &amp; articles',
        date=f'Published on this site: <time datetime="{PUBLISHED}">5 December 2026</time>',
        meta='Article',
        read='Read the article →',
    ),
    'de': dict(
        description=DECK['de'],
        alt='Zeitachse «Thinking leaves the skull»: von der Biologie über Schrift, Buchdruck, Encyclopédie, Industrialisierung, Telegraf, Radio, Computer und das Web bis zu AI – die Schritte rücken immer näher zusammen.',
        caption='Das Denken verlässt den Schädel: Die Biologie arbeitete in Millionen Jahren, AI bewegt sich in Monaten.',
        eyebrow='ARTIKEL',
        back='Alle Posts &amp; Artikel',
        date=f'Auf dieser Website seit: <time datetime="{PUBLISHED}">5. Dezember 2026</time>',
        meta='Artikel',
        read='Auf Deutsch lesen →',
    ),
}

NOTE = {
    'en': 'Claude helped me shape this article and the two graphics. The thoughts – and the hundreds of keynotes – are mine.',
    'de': 'Claude hat mir geholfen, diesen Artikel und die beiden Grafiken zu formen. Die Gedanken – und die hunderten Keynotes – sind meine.',
}

SIGN = '<div class="article-end"><span>/hugs/kay</span></div>'


def write_sources():
    """Plain-text copies in the format build_post expects: title, deck, body."""
    for lang in ('en', 'de'):
        body = (ROOT / f'content/thinking-{lang}.html').read_text()
        blocks = [html.unescape(re.sub(r'<[^>]+>', '', b)).strip()
                  for b in re.split(r'</p>|</h2>', body) if re.sub(r'<[^>]+>', '', b).strip()]
        (ROOT / f'content/thinking-{lang}.txt').write_text(
            TITLE[lang] + '\n\n' + DECK[lang] + '\n\n' + '\n\n'.join(blocks) + '\n')


def build():
    write_sources()
    build_post(EN, DE, IMAGE, 'thinking', COPY, width=1920, height=1080, deck=True)
    for lang, route in [('en', EN), ('de', DE)]:
        page = OUT / route.strip('/') / 'index.html'
        s = page.read_text()
        rich = (ROOT / f'content/thinking-{lang}.html').read_text().strip()
        note = f'<p class="archive-note">{html.escape(NOTE[lang])}</p>'
        s = re.sub(r'<div class="article-text">.*?</div>(?:<div class="article-end">.*?</div><p class="archive-note">.*?</p>)?',
                   lambda m: f'<div class="article-text">{rich}</div>{SIGN}{note}', s, count=1, flags=re.S)
        s = re.sub(r'(property="article:published_time" content=")\d{4}-\d{2}-\d{2}', rf'\g<1>{PUBLISHED}', s)
        page.write_text(s)
    print('Generated You Can’t Install a New Way of Thinking EN/DE.')


if __name__ == '__main__':
    build()
