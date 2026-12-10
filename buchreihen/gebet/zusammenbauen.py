# Baut die Gebetsbücher aus Teilen zusammen.
import re, pathlib
H = pathlib.Path(__file__).parent
def kopf(titel, stufe, thema, extra=""):
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>{titel}</title>
<link rel="stylesheet" href="../../design/dbz-buch.css">
<link rel="stylesheet" href="../../design/thema-{thema}.css">
<style>
  @page :left  {{ @top-left  {{ content: "Das Gebet des Propheten ﷺ"; }} }}
  @page :right {{ @top-right {{ content: "{stufe}"; }} }}
  @page cover {{ @top-left {{ content: none; }} @top-right {{ content: none; }} }}
{extra}</style></head>
'''
def cover(stufe):
    return f'''<section class="cover">
  <div class="deko"></div><div class="deko2"></div><div class="deko3"></div>
  <div class="reihe">Fiqh des Gebets</div>
  <div class="titel-ar">صِفَةُ صَلَاةِ النَّبِيِّ ﷺ</div>
  <h1>Das Gebet des Propheten <span class="saw">ﷺ</span></h1>
  <div class="sub">nach der Beschreibung von Šayḫ al-Albānī <span class="ar">رحمه الله</span></div>
  <div class="stufe">{stufe}</div>
  <div class="verlag">DEEN Bildungszentrum e.V.</div>
</section>
'''
def inhalt(html):
    items = re.findall(r'<div class="nr">(.*?)</div>\s*<h1>(.*?)</h1>', html)
    li = "".join(f"<li><b>{n.replace('Kapitel ','')}</b>{t}</li>" for n,t in items)
    return li
def muster_kap4(stufe="oberstufe"):
    s = (H/f'musterkapitel/{stufe}.html').read_text()
    return s[s.index('<header class="kapitel-kopf">'):s.index('</body>')]

def ober():
    teile = (H/'oberstufe/kapitel-01-03.html').read_text() + muster_kap4() \
        + (H/'oberstufe/kapitel-05-09.html').read_text() + (H/'oberstufe/kapitel-10-13.html').read_text()
    titelei = f'''<section class="titelei">
<h1>Vorwort</h1>
<p>Der Prophet <span class="saw">ﷺ</span> sagte: „Betet, wie ihr mich beten seht“ (al-Buḫārī 631). Dieses Buch folgt deshalb Schritt für Schritt der Beschreibung des Gebets durch Šayḫ Muḥammad Nāṣir ad-Dīn al-Albānī <span class="ar">رحمه الله</span>, einem der großen Hadithgelehrten des 20. Jahrhunderts. Grundlage sind seine „Kurzgefasste Beschreibung des Gebets des Propheten ﷺ“ (Talḫīṣ) mit ihren nummerierten Lehrpunkten und sein ausführliches Werk „Ṣifat Ṣalāt an-Nabī ﷺ“. Die Zahlen in Klammern, etwa <span class="lp">(29)</span>, sind seine Lehrpunkte.</p>
<p>Für die Klassen 5 und 6 nennen wir zu wichtigen Fragen auch die Ansichten der vier Rechtsschulen. So lernst du, dass Gelehrte mit Belegen zu verschiedenen Ergebnissen kommen können, und dass wir alle zu demselben Ziel streben: der Sunna des Propheten <span class="saw">ﷺ</span> zu folgen. Die Imame selbst haben uns das gelehrt:</p>
<ul class="kompakt">
  <li><b>Abū Ḥanīfa:</b> „Wenn ein Hadith authentisch ist, dann ist er meine Lehre.“</li>
  <li><b>Mālik:</b> „Ich bin nur ein Mensch; ich irre und treffe das Richtige. Prüft meine Meinung: Was mit Buch und Sunna übereinstimmt, nehmt an.“</li>
  <li><b>aš-Šāfiʿī:</b> „Wenn ihr in meinem Buch etwas findet, das der Sunna widerspricht, dann sagt nach der Sunna und lasst, was ich gesagt habe.“</li>
  <li><b>Aḥmad:</b> „Ahme weder mich nach noch Mālik noch aš-Šāfiʿī, sondern nimm, woher sie genommen haben.“</li>
</ul>
<h1 style="margin-top:4mm">So arbeitest du mit diesem Buch</h1>
<div class="kasten beleg"><span class="label">Beleg · Qurʾān</span><p style="margin:0">Hier stehen Verse und Hadithe im arabischen Wortlaut mit Übersetzung und Quelle.</p></div>
<div class="kasten ikhtilaf"><span class="label">Meinungsverschiedenheit</span><p style="margin:0">Die Ansichten der Rechtsschulen und al-Albānīs, mit einer kurzen Abwägung.</p></div>
<div class="kasten merke"><span class="label">Merke · Hefteintrag</span><p style="margin:0">Das Wichtigste zum Wiederholen und zum Abschreiben ins Heft.</p></div>
</section>
<section class="titelei">
<h1>Inhalt</h1>
<ol class="inhalt-liste">{inhalt(teile)}</ol>
</section>
'''
    stufe = "Oberstufe · Klasse 5–6"
    html = kopf("Das Gebet des Propheten – Oberstufe", stufe, "ober") + '<body class="ober">\n' + cover(stufe) + titelei + teile + "</body></html>"
    (H/'oberstufe/gebet-oberstufe.html').write_text(html)

def mittel():
    teile = (H/'mittelstufe/kapitel.html').read_text().replace('<!--KAP4-->', muster_kap4('mittelstufe'))
    titelei = f'''<section class="titelei">
<h1>Liebe Schülerin, lieber Schüler</h1>
<p>Der Prophet <span class="saw">ﷺ</span> sagte: „Betet, wie ihr mich beten seht“ (al-Buḫārī). In diesem Buch lernst du Schritt für Schritt, wie der Prophet <span class="saw">ﷺ</span> gebetet hat – von der Gebetsrichtung bis zum Salām. Wir folgen dabei der Beschreibung von Šayḫ al-Albānī <span class="ar">رحمه الله</span>, einem großen Gelehrten des Hadith.</p>
<p>Lies jedes Kapitel mit deinem Lehrer, lerne die arabischen Worte auswendig und übe das Gebet zu Hause mit deiner Familie. Möge Allah dein Gebet annehmen!</p>
<h1 style="margin-top:4mm">So arbeitest du mit diesem Buch</h1>
<div class="kasten beleg"><span class="label">Beleg</span><p style="margin:0">Ein Vers oder Hadith auf Arabisch, mit Übersetzung und Quelle.</p></div>
<div class="kasten hinweis"><span class="label">Gut zu wissen</span><p style="margin:0">Etwas Zusätzliches für Neugierige.</p></div>
<div class="kasten merke"><span class="label">Merke</span><p style="margin:0">Das Wichtigste zum Wiederholen.</p></div>
<div class="kasten aufgaben"><span class="label">Aufgaben</span><p style="margin:0">Übungen für den Unterricht und für zu Hause.</p></div>
</section>
<section class="titelei">
<h1>Inhalt</h1>
<ol class="inhalt-liste">{inhalt(teile)}</ol>
</section>
'''
    stufe = "Mittelstufe · Klasse 3–4"
    html = kopf("Das Gebet des Propheten – Mittelstufe", stufe, "mittel") + '<body class="mittel">\n' + cover(stufe) + titelei + teile + "</body></html>"
    (H/'mittelstufe/gebet-mittelstufe.html').write_text(html)

def grund():
    teile = (H/'grundstufe/kapitel.html').read_text().replace('<!--KAP4-->', muster_kap4('grundstufe'))
    titelei = f'''<section class="titelei">
<h1>Assalāmu ʿalaykum!</h1>
<p>Du lernst jetzt beten – so wie der Prophet <span class="saw">ﷺ</span> gebetet hat. Er hat gesagt: „Betet so, wie ihr mich beten seht.“</p>
<p>In jedem Kapitel lernst du einen Schritt. Schau dir die Bilder genau an, lerne die arabischen Worte und mach alles mit deinem Lehrer und deinen Eltern nach. Möge Allah dich lieben und dein Gebet annehmen!</p>
<h1 style="margin-top:4mm">Inhalt</h1>
<ol class="inhalt-liste">{inhalt(teile)}</ol>
</section>
'''
    stufe = "Grundstufe · Klasse 1–2"
    html = kopf("Das Gebet des Propheten – Grundstufe", stufe, "grund") + '<body class="grund">\n' + cover(stufe) + titelei + teile + "</body></html>"
    (H/'grundstufe/gebet-grundstufe.html').write_text(html)

if __name__ == "__main__":
    import sys
    for f in sys.argv[1:] or ["ober"]:
        globals()[f]()
    print("ok")
