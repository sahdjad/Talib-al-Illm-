#!/usr/bin/env python3
"""Setzt die Bücher der Reihe „Propheten und Sira“ aus Textquellen (*.txt) zu HTML und PDF.

Aufruf:  python3 setzen.py ober|mittel|grund [--nur-html]

Auszeichnung in den Textdateien (eine Datei je Kapitel, Reihenfolge nach Dateiname):
  = Teil I | Titel | arabischer Titel | Inhalt        Teil-Seite
  # Titel | arabischer Titel | Quellenzeile            Kapitelanfang (neue Seite, Nummer automatisch)
  > Lernziel
  ## Abschnitt      ### Unterabschnitt
  ::: art | Zusatz zum Etikett                         Kasten öffnen; ::: schließt
      art = quran sunna salaf aqida manhaj isr merke aufgaben ikhtilaf najjar hinweis wortschatz
      im Kasten:  ar: Arabisch   de: Bedeutung   q: Quelle   be: Bewertung (Israʾīliyyāt)
                  fr: Frage (Ikhtilāf)   ab: Abwägung   t: Kurzzeile (Merke)   - Liste   1. nummerierte Liste
                  Zeilen „a | b“ in ikhtilaf bilden die Tabelle, in wortschatz „arabisch | Umschrift | Deutsch“
  !bild datei | Bildunterschrift [| halb]
  ~ Zeitleiste:  ~ Jahr | Ereignis
  ---  Seitenumbruch
Inline: **fett**  *kursiv*  [ar:…] Arabisch  ﷺ  {as} = ʿalayhi s-salām  {ra}/{raha}/{rahuma}/{rahum}
"""
import html, re, subprocess, sys, pathlib

HIER = pathlib.Path(__file__).resolve().parent
STUFEN = {
    'ober':   dict(klasse='ober',   thema='thema-ober.css',   stufe='Oberstufe · Klasse 5–6'),
    'mittel': dict(klasse='mittel', thema='thema-mittel.css', stufe='Mittelstufe · Klasse 3–4'),
    'grund':  dict(klasse='grund',  thema='thema-grund.css',  stufe='Grundstufe · Klasse 1–2'),
}
LABEL = {
    'quran': 'Qurʾān', 'sunna': 'Sunna', 'salaf': 'Aus den Worten der Salaf', 'aqida': 'ʿAqīda',
    'manhaj': 'Manhaj', 'isr': 'Israʾīliyyāt · nur zur Kenntnis', 'merke': 'Merke', 'aufgaben': 'Aufgaben',
    'ikhtilaf': 'Meinungsverschiedenheit', 'najjar': 'Hier folgt an-Naǧǧār', 'hinweis': 'Hinweis',
    'wortschatz': 'Wortschatz', 'fragen': 'Fragen', 'gelehrte': 'Aus den Worten der Gelehrten',
}
SYM = {'aqida', 'manhaj'}
TEILNR = {}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[ar:(.+?)\]', r'<span class="ar-inline ar">\1</span>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = t.replace('ﷺ', '<span class="saw">ﷺ</span>')
    t = t.replace('{as}', '<span class="as">عَلَيْهِ السَّلَامُ</span>')
    t = t.replace('{ahs}', '<span class="as">عَلَيْهِمُ السَّلَامُ</span>')
    t = t.replace('{ra}', '<span class="as">رَضِيَ اللهُ عَنْهُ</span>')
    t = t.replace('{raha}', '<span class="as">رَضِيَ اللهُ عَنْهَا</span>')
    t = t.replace('{rahuma}', '<span class="as">رَضِيَ اللهُ عَنْهُمَا</span>')
    t = t.replace('{rahum}', '<span class="as">رَضِيَ اللهُ عَنْهُمْ</span>')
    t = t.replace('{rh}', '<span class="as">رَحِمَهُ اللهُ</span>')
    t = t.replace(' -- ', ' – ')
    return t

class Satz:
    def __init__(self, stufe):
        self.stufe = stufe
        self.out = []
        self.kap = 0
        self.abschnitt = 0
        self.erster_absatz = False
        self.toc = []
        self.reg_offen = False
        self.teil_nr = 0

    def kasten(self, art, zusatz, zeilen):
        label = LABEL.get(art, art)
        if zusatz:
            label = zusatz if art in ('hinweis', 'merke', 'aufgaben', 'fragen', 'gelehrte') else f'{label} · {zusatz}'
        sym = '<span class="sym"></span>' if art in SYM else ''
        if art == 'wortschatz':
            rows = ''.join('<tr><td class="a">%s</td><td class="u">%s</td><td>%s</td></tr>' % tuple(inline(x.strip()) for x in z.split('|'))
                           for z in zeilen if z.strip())
            return f'<div class="wortschatz"><span class="label">{inline(label)}</span><table>{rows}</table></div>'
        cls = {'isr': 'isr', 'gelehrte': 'salaf', 'fragen': 'aufgaben fragen', 'quran': 'koran'}.get(art, art)
        teile = [f'<div class="kasten {cls}"><span class="label">{sym}{inline(label)}</span>']
        liste, tabelle = None, []
        def flush():
            nonlocal liste, tabelle
            if liste:
                tag, items = liste
                teile.append(f'<{tag}>' + ''.join(f'<li>{i}</li>' for i in items) + f'</{tag}>')
                liste = None
            if tabelle:
                teile.append('<table>' + ''.join('<tr><td>%s</td><td>%s</td></tr>' % (inline(a), inline(b)) for a, b in tabelle) + '</table>')
                tabelle = []
        for z in zeilen:
            s = z.strip()
            if not s:
                flush(); continue
            m = re.match(r'(ar|de|q|be|fr|ab|t|p):\s(.*)', s)
            if m:
                flush(); k, v = m.groups()
                if k == 'ar': teile.append(f'<div class="ar-zeile">{html.escape(v)}</div>')
                elif k == 'de': teile.append(f'<p class="uebers">{inline(v)}</p>')
                elif k == 'q': teile.append(f'<span class="quelle">{inline(v)}</span>')
                elif k == 'be': teile.append(f'<p class="bewertung">{inline(v)}</p>')
                elif k == 'fr': teile.append(f'<div class="frage">{inline(v)}</div>')
                elif k == 'ab': teile.append(f'<div class="abwaegung"><b>Abwägung:</b> {inline(v)}</div>')
                elif k == 't': teile.append(f'<div class="titel">{inline(v)}</div>')
                elif k == 'p': teile.append(f'<p>{inline(v)}</p>')
                continue
            m = re.match(r'(-|\d+\.)\s+(.*)', s)
            if m:
                tag = 'ul' if m.group(1) == '-' else 'ol'
                if liste and liste[0] != tag: flush()
                if not liste: liste = (tag, [])
                liste[1].append(inline(m.group(2))); continue
            if art == 'ikhtilaf' and ' | ' in s:
                a, b = s.split(' | ', 1); tabelle.append((a, b)); continue
            if liste:  # Fortsetzung eines Listenpunkts
                liste[1][-1] += ' ' + inline(s); continue
            flush(); teile.append(f'<p>{inline(s)}</p>')
        flush()
        teile.append('</div>')
        return ''.join(teile)

    def datei(self, text):
        zeilen = text.split('\n')
        i, absatz = 0, []
        def absatz_aus():
            nonlocal absatz
            if absatz:
                cls = ' class="erz"' if self.erster_absatz else ''
                self.erster_absatz = False
                self.out.append(f'<p{cls}>{inline(" ".join(absatz))}</p>')
                absatz = []
        while i < len(zeilen):
            z = zeilen[i].rstrip()
            s = z.strip()
            if s.startswith('//'):
                i += 1; continue
            if not s:
                absatz_aus(); i += 1; continue
            if s.startswith(':::'):
                absatz_aus()
                kopf = s[3:].strip()
                art, _, zusatz = kopf.partition('|')
                inhalt = []
                i += 1
                while i < len(zeilen) and zeilen[i].strip() != ':::':
                    inhalt.append(zeilen[i]); i += 1
                self.out.append(self.kasten(art.strip(), zusatz.strip(), inhalt))
                i += 1; continue
            if s.startswith('= '):
                absatz_aus()
                nr, titel, ar, inh = (x.strip() for x in (s[2:].split('|') + ['', '', ''])[:4])
                self.toc.append(('teil', nr, titel))
                self.teil_nr += 1
                if self.stufe == 'grund':
                    if self.reg_offen:
                        self.out.append('</div>')
                    self.out.append(f'<div class="register" style="page:reg{self.teil_nr}">')
                    self.reg_offen = True
                self.out.append(f'<section class="teil"><div class="tnr">{inline(nr)}</div><div class="linie"></div><h1>{inline(titel)}</h1>'
                                f'<div class="tar">{html.escape(ar)}</div><div class="linie"></div><div class="tinhalt">{inline(inh)}</div></section>')
                i += 1; continue
            if s.startswith('# '):
                absatz_aus()
                titel, ar, quelle = (x.strip() for x in (s[2:].split('|') + ['', ''])[:3])
                self.kap += 1; self.abschnitt = 0
                self.toc.append(('kap', self.kap, titel))
                q = f'<div class="quelle">{inline(quelle)}</div>' if quelle else ''
                self.out.append(f'<header class="kapitel-kopf"><div class="nr">Kapitel {self.kap}</div><h1>{inline(titel)}</h1>'
                                f'<div class="ar-titel">{html.escape(ar)}</div>{q}</header>')
                self.erster_absatz = True
                i += 1; continue
            if s.startswith('> '):
                absatz_aus(); self.out.append(f'<div class="lernziel">{inline(s[2:])}</div>'); i += 1; continue
            if s.startswith('### '):
                absatz_aus(); self.out.append(f'<h3>{inline(s[4:])}</h3>'); i += 1; continue
            if s.startswith('## '):
                absatz_aus(); self.abschnitt += 1
                nr = chr(64 + self.abschnitt) if self.stufe == 'ober' else str(self.abschnitt)
                self.out.append(f'<h2><span class="nr">{nr}</span>{inline(s[3:])}</h2>'); i += 1; continue
            if s.startswith('!bild '):
                absatz_aus()
                teile = [x.strip() for x in s[6:].split('|')]
                cls = ' halb' if len(teile) > 2 and teile[2] == 'halb' else ''
                cap = f'<div class="cap">{inline(teile[1])}</div>' if len(teile) > 1 and teile[1] else ''
                self.out.append(f'<div class="bild{cls}"><img src="{teile[0]}">{cap}</div>'); i += 1; continue
            if s.startswith('~ '):
                absatz_aus()
                eintraege = []
                while i < len(zeilen) and zeilen[i].strip().startswith('~ '):
                    j, e = zeilen[i].strip()[2:].split('|', 1)
                    eintraege.append(f'<div class="j">{inline(j.strip())}</div><div>{inline(e.strip())}</div>'); i += 1
                self.out.append('<div class="zeitleiste">' + ''.join(eintraege) + '</div>'); continue
            if s == '---':
                absatz_aus(); self.out.append('<div style="break-after:page"></div>'); i += 1; continue
            if s.startswith('<'):
                absatz_aus(); self.out.append(s); i += 1; continue
            absatz.append(s); i += 1
        absatz_aus()


def toc_html(toc, seiten):
    z = ['<section class="inhalt"><h1>Inhalt</h1>']
    for art, nr, titel in toc:
        s = seiten.get((art, nr), '')
        if art == 'teil':
            z.append(f'<div class="tz">{inline(str(nr))} · {inline(titel)}</div>')
        else:
            z.append(f'<div class="z"><span class="n">{nr}</span><span class="t">{inline(titel)}</span><span class="s">{s}</span></div>')
    z.append('</section>')
    return '\n'.join(z)


def belege_laden():
    """Alle Koran-/Sunna-Kästen der Oberstufe, damit die anderen Stufen dieselben (geprüften) Texte übernehmen."""
    belege = []
    for f in sorted((HIER / 'ober').glob('[0-9]*.txt')):
        for m in re.finditer(r'^::: (quran|sunna)([^\n]*)\n(.*?)\n:::', f.read_text(), re.S | re.M):
            q = re.search(r'^q: (.*)$', m.group(3), re.M)
            belege.append((m.group(1), q.group(1) if q else '', m.group(3)))
    return belege


def belege_einsetzen(text, belege, name):
    aus = []
    for z in text.split('\n'):
        m = re.match(r'@(Q|S) (.+?)(?:\s*\|\s*(.*))?$', z.strip())
        if not m:
            aus.append(z); continue
        art = 'quran' if m.group(1) == 'Q' else 'sunna'
        ref, zusatz = m.group(2).strip(), (m.group(3) or '').strip()
        treffer = [b for b in belege if b[0] == art and re.search(r'(?<![\d])' + re.escape(ref) + r'(?![\d])', b[1])]
        if not treffer:
            raise SystemExit(f'{name}: Beleg nicht gefunden: {z}')
        kopf = f'::: {art}' + (f' | {zusatz}' if zusatz else '')
        aus += [kopf, treffer[0][2], ':::']
    return '\n'.join(aus)


def bauen(stufe, nur_html=False):
    cfg = STUFEN[stufe]
    ordner = HIER / stufe
    kopf = (ordner / '_kopf.html').read_text()
    satz = Satz(stufe)
    belege = belege_laden()
    for f in sorted(ordner.glob('[0-9]*.txt')):
        satz.datei(belege_einsetzen(f.read_text(), belege, f.name))
    if satz.reg_offen:
        satz.out.append('</div>')
    ziel = HIER / f'{stufe}.html'
    def schreiben(seiten):
        teile = kopf.replace('{{INHALT}}', toc_html(satz.toc, seiten) if seiten is not None else '')
        teile = teile.replace('{{STUFE}}', cfg['stufe'])
        ziel.write_text(teile.replace('{{TEXT}}', '\n'.join(satz.out)) + '\n</body>\n</html>\n')
    seiten = {k[:2]: '00' for k in [(a, n) for a, n, _ in satz.toc]}
    schreiben(seiten)
    if nur_html:
        return
    pdf = HIER / f'{stufe}.pdf'
    def render():
        subprocess.run(['node', str(HIER.parent / 'build.cjs'), str(ziel)], check=True)
    render()
    # Seitenzahlen ermitteln und eintragen
    for _ in range(2):
        txt = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True).stdout.split('\f')
        gefunden = {}
        for nr, seite in enumerate(txt, start=1):
            for m in re.finditer(r'^\s*KAPITEL (\d+)\s*$', seite, re.M | re.I):
                gefunden.setdefault(('kap', int(m.group(1))), nr)
        schreiben(gefunden)
        render()
    print('fertig:', pdf, 'Seiten:', len(txt) - 1)


if __name__ == '__main__':
    bauen(sys.argv[1], '--nur-html' in sys.argv)
