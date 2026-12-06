"""Privacy pages and the Morning Digest block. No analytics script, no consent banner."""
import re
from pathlib import Path
from build_german import alternates, switch, de_nav
ROOT=Path(__file__).parent
OUT=ROOT/'public'

DIGEST='https://www.linkedin.com/newsletters/journeyman-s-morning-digest-7532402789830938625/'

def newsletter(de):
    """The Morning Digest on LinkedIn – the one newsletter on this site."""
    eyebrow='THE DIGITAL JOURNEYMAN’S MORNING DIGEST'
    title='Meine Morgenzeitung. Mo, Mi, Fr.' if de else 'My morning newspaper. Mon, Wed, Fri.'
    text=('Ich lese die News, damit Du die Geschichten bekommst, die für Menschen und Transformation zählen – jeweils mit dem Grund, warum sie mir wichtig sind und warum sie Dir wichtig sein könnten. Kostenlos auf LinkedIn, auf Englisch.' if de else 'I read the news so you get the stories that matter for people and transformation – each with why it matters to me, and why it might matter to you. Free on LinkedIn.')
    button='Auf LinkedIn abonnieren ↗' if de else 'Subscribe on LinkedIn ↗'
    return f'<section class="subscription" id="subscribe" aria-labelledby="subscribe-heading"><div class="subscription-copy"><h2 id="subscribe-heading">{title}</h2></div><div class="subscription-form"><a href="{DIGEST}" target="_blank" rel="noopener noreferrer"><img src="/assets/morning-digest-masthead.webp" alt="The Digital Journeyman’s Morning Digest – est. 2026, Zürich, price: free" width="1760" height="240" loading="lazy" style="display:block;width:100%;height:auto;margin-bottom:1.25rem"></a><p style="line-height:1.5">{text}</p><p style="margin-top:1.25rem"><a class="newsletter-open" href="{DIGEST}" target="_blank" rel="noopener noreferrer">{button}</a></p></div></section>'

EN='''<h1>Privacy</h1><p>Last updated: 6 December 2026</p>
<h2>Who is responsible?</h2><p>Kay Lummitsch, Zürich, Switzerland. For privacy questions, access or deletion requests, contact <a href="mailto:kay@kaylummitsch.com">kay@kaylummitsch.com</a>.</p>
<h2>Website hosting and enquiries</h2><p>Cloudflare hosts and delivers this website. Visiting it sends technical connection data, including your IP address, requested address and browser information, to Cloudflare. This is used to deliver and protect the website. Kay only sees aggregated request statistics from Cloudflare; this website runs no analytics script and sets no cookies.</p><p>If you submit an Interview Rides enquiry, we process the information you enter, including your name, email address, riding preference, topic and region, to respond and plan the conversation. Enquiries are stored in Cloudflare D1 and an email notification is sent to Kay’s Gmail inbox. Cloudflare and Google therefore process the relevant data. The form has no public list of enquiries. Please do not include sensitive personal information.</p>
<h2>November conversations</h2><p>For a November meeting request, we process your name, email, topic, preferred date/time and format to arrange a free, no-obligation conversation. These requests are stored with Cloudflare and emailed to Kay, using a separate November category. They do not subscribe you to a newsletter. Conversations are confidential: no recording or automatic transcription. Please send only a short topic, not confidential details or other people’s personal data. A request does not reserve a time; Kay confirms personally. Google Meet, telephone or another platform by arrangement; the chosen provider processes connection data during the call.</p>
<h2>Newsletter</h2><p>The Morning Digest is published on LinkedIn. This website only links to it and loads nothing from LinkedIn. If you subscribe there, LinkedIn processes your data under its own privacy rules.</p>
<h2>What is saved in your browser?</h2><p>If you choose a language, we save that preference in your browser (kay-language). This helps us respect your choice. They are not advertising identifiers. Clearing your browser storage removes it. If storage is unavailable, your choice may not survive a page change.</p>
<h2>Providers, retention and your rights</h2><p>Cloudflare and Google may process data outside Switzerland, including in the United States or other countries. Their own privacy information describes their processing and safeguards. We keep enquiry and correspondence data for as long as needed to respond, organise agreed activities and meet applicable retention obligations.</p><p>You can ask about your data, request correction or deletion, withdraw consent and contact the competent data protection authority, including Switzerland’s FDPIC. Requests and applicable rights depend on the processing and relevant law.</p><ul><li><a href="https://www.cloudflare.com/privacypolicy/">Cloudflare privacy information</a></li><li><a href="https://policies.google.com/privacy">Google privacy information</a></li><li><a href="https://www.edoeb.admin.ch/en">Swiss FDPIC</a></li></ul><p>External links, such as LinkedIn, open the respective provider’s website. Their privacy rules apply there.</p>'''
DE='''<h1>Datenschutz</h1><p>Stand: 6. Dezember 2026</p>
<h2>Wer ist verantwortlich?</h2><p>Kay Lummitsch, Zürich, Schweiz. Für Datenschutzfragen, Auskunfts- oder Löschanfragen: <a href="mailto:kay@kaylummitsch.com">kay@kaylummitsch.com</a>.</p>
<h2>Website-Betrieb und Anfragen</h2><p>Cloudflare betreibt diese Website und liefert ihre Inhalte aus. Beim Besuch erhält Cloudflare technische Verbindungsdaten, darunter Deine IP-Adresse, die angefragte Adresse und Browserinformationen. Diese dienen der Auslieferung und dem Schutz der Website. Kay sieht nur zusammengefasste Anfragestatistiken von Cloudflare; diese Website verwendet kein Analyse-Skript und setzt keine Cookies.</p><p>Wenn Du eine Interview-Rides-Anfrage absendest, verarbeiten wir Deine Angaben, darunter Name, E-Mail-Adresse, Fahrwunsch, Thema und Region, um zu antworten und das Gespräch zu planen. Anfragen werden in Cloudflare D1 gespeichert; Kay erhält eine Benachrichtigung in seinem Gmail-Postfach. Cloudflare und Google verarbeiten deshalb die entsprechenden Daten. Es gibt keine öffentliche Liste der Anfragen. Bitte gib keine besonders schützenswerten persönlichen Informationen ein.</p>
<h2>November-Gespräche</h2><p>Für eine November-Terminanfrage verarbeiten wir Name, E-Mail-Adresse, Themenstichwort, Wunschdatum/-zeit und Gesprächsformat, um ein kostenloses, unverbindliches Gespräch zu vereinbaren. Die Anfragen werden bei Cloudflare gespeichert und Kay per E-Mail zugestellt, mit einer eigenen November-Kategorie. Es entsteht keine Newsletter-Anmeldung. Das Gespräch ist vertraulich: keine Aufzeichnung oder automatische Transkription. Bitte sende nur ein Stichwort, keine vertraulichen Details oder persönlichen Daten anderer Menschen. Eine Anfrage reserviert keinen Termin; Kay bestätigt persönlich. Google Meet, Telefon oder eine andere Plattform nach Absprache; beim Gespräch verarbeitet der gewählte Anbieter Verbindungsdaten.</p>
<h2>Newsletter</h2><p>Der Morning Digest erscheint auf LinkedIn. Diese Website verlinkt ihn nur und lädt nichts von LinkedIn. Wenn Du ihn dort abonnierst, verarbeitet LinkedIn Deine Daten nach seinen eigenen Datenschutzregeln.</p>
<h2>Was wird in Deinem Browser gespeichert?</h2><p>Wenn Du eine Sprache auswählst, speichern wir diese Präferenz in Deinem Browser (kay-language). Damit respektieren wir Deine Auswahl. Sie ist keine Werbekennung. Wenn Du Deinen Browserspeicher löschst, wird sie entfernt. Ist die Speicherung nicht verfügbar, kann Deine Auswahl beim Seitenwechsel verloren gehen.</p>
<h2>Dienstleister, Aufbewahrung und Deine Rechte</h2><p>Cloudflare und Google können Daten ausserhalb der Schweiz verarbeiten, darunter in den USA oder anderen Ländern. Ihre eigenen Datenschutzinformationen erläutern Verarbeitung und Schutzmassnahmen. Anfragen und Korrespondenz bewahren wir so lange auf, wie es für die Antwort, vereinbarte Aktivitäten und geltende Aufbewahrungspflichten nötig ist.</p><p>Du kannst Auskunft, Berichtigung oder Löschung anfragen, eine Zustimmung widerrufen und Dich an die zuständige Datenschutzbehörde wenden, darunter den Schweizer EDÖB. Die anwendbaren Rechte richten sich nach der Verarbeitung und dem geltenden Recht.</p><ul><li><a href="https://www.cloudflare.com/privacypolicy/">Datenschutz bei Cloudflare</a></li><li><a href="https://policies.google.com/privacy">Datenschutz bei Google</a></li><li><a href="https://www.edoeb.admin.ch/de">Schweizer EDÖB</a></li></ul><p>Externe Links, etwa zu LinkedIn, öffnen die Website des jeweiligen Anbieters. Dort gelten dessen Datenschutzregeln.</p>'''

def build():
    template=(OUT/'writing/turning-sixty/index.html').read_text()
    for de,route,body in [(False,'/privacy/',EN),(True,'/de/datenschutz/',DE)]:
        lang='de' if de else 'en'; title='Datenschutz' if de else 'Privacy'
        source=re.sub(r'<main\b.*?</main>',lambda m:'<main id="main" class="reading privacy-copy">'+body+'</main>',template,count=1,flags=re.S)
        source=re.sub(r'<title>.*?</title>',f'<title>{title} | Kay Lummitsch</title>',source,count=1)
        source=re.sub(r'<meta (?:name="(?:description|twitter:[^"]+)"|property="(?:og:[^"]+|article:[^"]+)")[^>]*>','',source)
        source=re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>','',source)
        source=re.sub(r'<div class="language-switch".*?</div>',switch('/privacy/','/de/datenschutz/',lang),source,count=1)
        source=source.replace('<html lang="en">',f'<html lang="{lang}">')
        source=source.replace('</head>',f'<link rel="canonical" href="https://kaylummitsch.com{route}">'+alternates('/privacy/','/de/datenschutz/')+'</head>',1)
        if de:
            source=re.sub(r'<a class="skip".*?</header>',de_nav('/privacy/','/de/datenschutz/'),source,count=1,flags=re.S)
            source=source.replace('Skip to content','Zum Inhalt').replace('Find me on LinkedIn ↗','Auf LinkedIn verbinden ↗').replace('Made with curiosity. /kay','Mit Neugier gemacht. /kay')
        target=OUT/route.strip('/')/'index.html';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(source)
    for page in OUT.rglob('*.html'):
        s=page.read_text();de='<html lang="de">' in s
        s=re.sub(r'<script>\s*\(function\(s,e,n,d,er\).*?</script>','',s,flags=re.S)
        s=re.sub(r'<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->','',s,flags=re.S)
        s=re.sub(r'<section class="subscription".*?</section>',lambda m:newsletter(de),s,flags=re.S)
        link='Datenschutz' if de else 'Privacy';route='/de/datenschutz/' if de else '/privacy/'
        s=re.sub(r'<button type="button" class="privacy-footer-button" data-privacy-settings>.*?</button>','',s,flags=re.S)
        if f'<a href="{route}">{link}</a>' not in s:s=s.replace('</footer>',f'<a href="{route}">{link}</a></footer>')
        s=s.replace('<script src="/privacy.js" defer></script>','')
        if '/privacy.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/privacy.css"></head>',1)
        s=re.sub(r'<noscript><p class="privacy-noscript">.*?</p></noscript>','',s,flags=re.S)
        page.write_text(s)
