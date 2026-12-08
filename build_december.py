"""Publish two December articles (EN/DE): "The Book I Was Allowed to Read" and "Wolf Larsen With a Heart".

Same pattern as build_thinking.py: text in content/<slug>-{en,de}.html, build_post makes the page shell
and the homepage card, then the body is swapped for the HTML. Both covers are AI illustrations. Idempotent.
"""
import html
import re
from pathlib import Path
from build_apis_sexy import build_post

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
SIGN = '<div class="article-end"><span>/hugs/kay</span></div>'

ARTICLES = [
    dict(
        slug='book-allowed',
        en='/writing/the-book-i-was-allowed-to-read/',
        de='/de/artikel/das-buch-das-ich-lesen-durfte/',
        image='book-i-was-allowed-to-read.webp',
        published='2026-12-08',
        title={'en': 'The Book I Was Allowed to Read', 'de': 'Das Buch, das ich lesen durfte'},
        deck={'en': 'What Carl Friedrich von Weizsäcker taught me about AI, almost fifty years early.',
              'de': 'Was mir Carl Friedrich von Weizsäcker über AI beigebracht hat, fast fünfzig Jahre zu früh.'},
        alt={'en': 'Illustration: the twelve-year-old Kay (1978) and Carl Friedrich von Weizsäcker, each reading the same glowing book, connected by a dotted orange arc.',
             'de': 'Illustration: der zwölfjährige Kay (1978) und Carl Friedrich von Weizsäcker lesen dasselbe leuchtende Buch, verbunden durch einen gepunkteten orangen Bogen.'},
        caption={'en': 'Two readers, almost fifty years apart. Cover illustration created with AI.',
                 'de': 'Zwei Lesende, fast fünfzig Jahre auseinander. Titelillustration mit AI erstellt.'},
        note={'en': 'Claude helped me shape this article. The cover illustration was created with AI. The father, the book and the fight with Odysseus are mine.',
              'de': 'Claude hat mir geholfen, diesen Artikel zu formen. Die Titelillustration wurde mit AI erstellt. Der Vater, das Buch und der Kampf mit Odysseus sind meine.'},
    ),
    dict(
        slug='wolf-larsen',
        en='/writing/wolf-larsen-with-a-heart/',
        de='/de/artikel/wolf-larsen-mit-herz/',
        image='wolf-larsen-with-a-heart.webp',
        published='2026-12-08',
        title={'en': 'Wolf Larsen With a Heart', 'de': 'Wolf Larsen mit Herz'},
        deck={'en': 'What a five-year-old learned from a TV sea captain, and what AI is still missing.',
              'de': 'Was ein Fünfjähriger von einem Fernseh-Kapitän gelernt hat, und was AI noch fehlt.'},
        alt={'en': 'Illustration: Kay, five years old, sits on the floor in December 1971 in front of an old tube TV, which shows the silhouette of a bearded sea captain crushing a potato.',
             'de': 'Illustration: Kay, fünf Jahre alt, sitzt im Dezember 1971 vor einem alten Röhrenfernseher, der die Silhouette eines bärtigen Kapitäns zeigt, der eine Kartoffel zerquetscht.'},
        caption={'en': 'December 1971. Cover illustration created with AI.',
                 'de': 'Dezember 1971. Titelillustration mit AI erstellt.'},
        note={'en': 'Claude helped me shape this article. The cover illustration was created with AI. The potato, the sea and the heart are mine.',
              'de': 'Claude hat mir geholfen, diesen Artikel zu formen. Die Titelillustration wurde mit AI erstellt. Die Kartoffel, die See und das Herz sind meine.'},
    ),
]

MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MONTHS_DE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']


def copy(a):
    y, m, d = (int(x) for x in a['published'].split('-'))
    p = a['published']
    return {
        'en': dict(description=a['deck']['en'], alt=a['alt']['en'], caption=a['caption']['en'], eyebrow='ARTICLE',
                   back='All posts &amp; articles', meta='Article', read='Read the article →',
                   date=f'Published on this site: <time datetime="{p}">{d} {MONTHS_EN[m-1]} {y}</time>'),
        'de': dict(description=a['deck']['de'], alt=a['alt']['de'], caption=a['caption']['de'], eyebrow='ARTIKEL',
                   back='Alle Posts &amp; Artikel', meta='Artikel', read='Auf Deutsch lesen →',
                   date=f'Auf dieser Website seit: <time datetime="{p}">{d}. {MONTHS_DE[m-1]} {y}</time>'),
    }


def write_sources(a):
    for lang in ('en', 'de'):
        body = (ROOT / f'content/{a["slug"]}-{lang}.html').read_text()
        blocks = [html.unescape(re.sub(r'<[^>]+>', '', b)).strip()
                  for b in re.split(r'</p>|</h2>', body) if re.sub(r'<[^>]+>', '', b).strip()]
        (ROOT / f'content/{a["slug"]}-{lang}.txt').write_text(
            a['title'][lang] + '\n\n' + a['deck'][lang] + '\n\n' + '\n\n'.join(blocks) + '\n')


def publish(a):
    write_sources(a)
    build_post(a['en'], a['de'], a['image'], a['slug'], copy(a), width=1672, height=941, deck=True)
    for lang, route in [('en', a['en']), ('de', a['de'])]:
        page = OUT / route.strip('/') / 'index.html'
        s = page.read_text()
        rich = (ROOT / f'content/{a["slug"]}-{lang}.html').read_text().strip()
        note = f'<p class="archive-note">{html.escape(a["note"][lang])}</p>'
        s = re.sub(r'<div class="article-text">.*?</div>(?:<div class="article-end">.*?</div><p class="archive-note">.*?</p>)?',
                   lambda m: f'<div class="article-text">{rich}</div>{SIGN}{note}', s, count=1, flags=re.S)
        s = re.sub(r'(property="article:published_time" content=")\d{4}-\d{2}-\d{2}', rf'\g<1>{a["published"]}', s)
        page.write_text(s)
    print(f'Generated {a["title"]["en"]} EN/DE.')


def build():
    for a in ARTICLES:
        publish(a)


if __name__ == '__main__':
    build()
