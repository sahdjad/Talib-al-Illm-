# Baut das Propheten-Malbuch (A4): "Die Geschichten der Propheten – zum Ausmalen".
# Keine Menschen, keine Propheten, keine Gefährten: nur Natur, Tiere und Gegenstände. Sprechen dürfen nur Tiere und Dinge.
import pathlib, subprocess
from bilder import BILDER, kaaba, svg
H = pathlib.Path(__file__).parent

# (Bild, Titel, arabischer Titel, Text, [Sprechblasen: (links %, oben %, Breite mm, Text oder '', Schwanz 'l'/'r')], Frage)
SEITEN = [
  ('schoepfung', 'Allah erschafft Himmel und Erde', 'خَلْقُ السَّمَاوَاتِ وَالْأَرْضِ',
   'Allah hat die Sonne, den Mond, die Sterne, die Berge und das Meer erschaffen. Alles, was Er erschaffen hat, preist Ihn.',
   [(32, 3, 50, 'Subḥāna llāh! Allah hat mich erschaffen.', 'l'), (58, 38, 42, '', 'or')], 'Was sagt der Mond? Schreib es in die leere Blase.'),
  ('arche', 'Die Arche von Nūḥ', 'سَفِينَةُ نُوحٍ',
   'Nūḥ baute auf Allahs Befehl ein großes Schiff. Von jedem Tier kam ein Paar mit. Die Wellen waren hoch wie Berge, aber die Arche war sicher.',
   [(34, 0, 50, 'Wir sind sicher! Allah passt auf uns auf.', 'l')], 'Male noch mehr Tierpaare in die Arche.'),
  ('kamel', 'Die Kamelstute des Propheten Ṣāliḥ', 'نَاقَةُ صَالِحٍ',
   'Das Volk Ṯamūd wohnte in Häusern aus Fels. Allah schenkte ihnen eine besondere Kamelstute als Zeichen. Ṣāliḥ sagte: Tut ihr nichts Böses!',
   [(55, 2, 46, '', 'r')], 'Was würde die Kamelstute sagen? Schreib es in die Blase.'),
  ('feuer', 'Das Feuer wird kühl', 'يَا نَارُ كُونِي بَرْدًا وَسَلَامًا',
   'Die Leute warfen Ibrāhīm in ein großes Feuer. Aber Allah sagte zum Feuer: Sei kühl und sicher für Ibrāhīm! Und das Feuer tat ihm nichts.',
   [(58, 0, 50, 'Allah hat gesagt: Ich soll kühl sein!', 'l')], 'Male das Feuer und die Blumen bunt aus.'),
  ('zamzam', 'Die Quelle Zamzam', 'زَمْزَمُ',
   'Hāǧar lief siebenmal zwischen den Hügeln aṣ-Ṣafā und al-Marwa. Da ließ Allah eine Quelle sprudeln: Zamzam. Bis heute trinken die Pilger davon.',
   [(2, 0, 48, 'Zamzam! Allah schenkt Wasser in der Wüste!', 'r')], 'Wie oft lief Hāǧar hin und her? Male sieben Tropfen.'),
  ('brunnen', 'Der Traum und der Brunnen', 'رُؤْيَا يُوسُفَ',
   'Yūsuf träumte von elf Sternen, der Sonne und dem Mond. Seine Brüder waren neidisch und warfen ihn in einen Brunnen. Aber Allah ließ ihn nicht allein.',
   [(70, 64, 42, '', 'or')], 'Was sagt die Sonne zu den Sternen? Zähle die Sterne: Sind es elf?'),
  ('fisch', 'Im Bauch des großen Fisches', 'يُونُسُ فِي بَطْنِ الْحُوتِ',
   'Yūnus war im Bauch eines großen Fisches. Im Dunkeln betete er: Lā ilāha illā Anta, subḥānaka, innī kuntu mina ẓ-ẓālimīn. Und Allah rettete ihn.',
   [(4, 0, 50, 'Ich höre jemanden, der Allah preist!', 'r')], 'Male das Meer blau und den Fisch in deiner Lieblingsfarbe.'),
  ('korb', 'Der Korb auf dem Nil', 'تَابُوتُ مُوسَى',
   'Die Mutter von Mūsā legte ihr Baby in einen Korb auf den Fluss, so wie Allah es ihr gesagt hatte. Der Korb schwamm bis zum Palast.',
   [(26, 28, 46, 'Ich trage etwas ganz Wertvolles!', 'l')], 'Was ist im Korb? Erzähle die Geschichte.'),
  ('meer', 'Das Meer teilt sich', 'انْفِلَاقُ الْبَحْرِ',
   'Vor Mūsā und seinem Volk war das Meer, hinter ihnen Firʿaun. Mūsā sagte: Mein Herr ist mit mir! Allah teilte das Meer, und sie gingen trocken hindurch.',
   [(34, 0, 36, '', 'r')], 'Was würde das Meer sagen? Folge den Fußspuren mit dem Finger.'),
  ('ameise', 'Die kluge Ameise', 'النَّمْلَةُ',
   'Sulaimān zog mit seinem Heer durch ein Tal. Eine kleine Ameise rief: Ameisen, geht in eure Häuser, damit ihr nicht zertreten werdet! Sulaimān lächelte und dankte Allah.',
   [(38, 28, 52, 'Ameisen, schnell in eure Häuser!', 'r')], 'Male noch mehr Ameisen auf die Seite.'),
  ('wiedehopf', 'Der Wiedehopf', 'الْهُدْهُدُ',
   'Der Wiedehopf kam zu Sulaimān und sagte: Ich habe ein Land gesehen, dort beten die Menschen die Sonne an. Der kleine Vogel wusste: Nur Allah wird angebetet!',
   [(2, 4, 52, 'Ich bringe dir sichere Nachricht aus Sabaʾ!', 'r')], 'Der Wiedehopf hat eine Krone aus Federn. Male sie bunt!'),
  ('palme', 'Die Palme von Maryam', 'نَخْلَةُ مَرْيَمَ',
   'Unter einer Palme kam ʿĪsā auf die Welt. Allah ließ frische Datteln von der Palme fallen und einen kleinen Bach fließen.',
   [(66, 44, 42, '', 'ol')], 'Was sagt die Palme? Wie viele Datteln hängen an ihr?'),
  ('hira', 'Die Höhle Ḥirāʾ', 'غَارُ حِرَاءٍ',
   'In dieser Höhle auf dem Berg kam der Engel Ǧibrīl zum ersten Mal zu unserem Propheten ﷺ und sagte: Lies! Das waren die ersten Worte des Qurʾān.',
   [], 'Male die Sterne gelb und den Berg braun.'),
  ('moschee', 'Die Moschee in Medina', 'الْمَسْجِدُ النَّبَوِيُّ',
   'In Medina baute der Prophet ﷺ mit seinen Gefährten die Moschee. Dort beteten sie zusammen. Bilāl rief zum Gebet.',
   [(54, 1, 44, 'Kommt zum Gebet!', 'r')], 'Male das Dach, die Tür und die Palme aus.'),
  ('kaaba', 'Die Kaʿba ist frei', 'جَاءَ الْحَقُّ',
   'Der Prophet ﷺ kam zurück nach Mekka und entfernte alle Götzen von der Kaʿba. Er sagte: Die Wahrheit ist gekommen! Seitdem wird hier nur Allah angebetet.',
   [(2, 0, 44, '', 'l')], 'Was sagt der Vogel über der Kaʿba?'),
]

CSS = '''
@font-face { font-family: "Schrift"; src: url(../../design/fonts/Nunito-var.ttf); font-weight: 200 1000; }
@font-face { font-family: "Mushaf"; src: url(../../design/fonts/AmiriQuran-400.ttf); }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Schrift", "Mushaf"; color: #1b2a23; }
.seite { width: 210mm; height: 296.5mm; padding: 14mm 16mm 12mm; position: relative; break-after: page; overflow: hidden; display: flex; flex-direction: column; }
.seite::before { content: ""; position: absolute; inset: 7mm; border: 1.2mm solid #0c3a2b; border-radius: 6mm; }
.seite::after { content: ""; position: absolute; inset: 9.5mm; border: .3mm solid #0c3a2b; border-radius: 4.5mm; }
.seite > * { position: relative; z-index: 1; }
.kopf { display: flex; align-items: center; gap: 5mm; margin-top: 2mm; }
.kreis { width: 20mm; height: 20mm; border-radius: 50%; background: #0c3a2b; color: #fff; font: 800 26pt "Schrift"; display: flex; align-items: center; justify-content: center; flex: none; }
.kopf h1 { font-size: 24pt; font-weight: 800; margin: 0; color: #0c3a2b; line-height: 1.1; }
.kopf .klein { font-size: 9.5pt; letter-spacing: .15em; text-transform: uppercase; color: #3d6b56; font-weight: 700; }
.ar { font-family: "Mushaf"; direction: rtl; text-align: center; font-size: 26pt; line-height: 1.8; color: #0c3a2b; margin: 1mm 0 0; }
.bild { flex: none; height: 128mm; border: .5mm dashed #9bb8a8; border-radius: 4mm; margin: 1mm 4mm 0; padding: 5mm; position: relative; }
.bild svg { width: 100%; height: 100%; }
.text { font-size: 14.5pt; line-height: 1.45; margin: 4mm 4mm 0; }
.frage { margin: 3mm 4mm 0; font-size: 12.5pt; font-weight: 700; color: #0c3a2b; display: flex; gap: 3mm; align-items: center; }
.frage::before { content: "✎"; font-size: 15pt; }
.blase { position: absolute; background: #fff; border: .7mm solid #111; border-radius: 9mm; padding: 3mm 4.5mm; min-height: 18mm;
  font-size: 13pt; font-weight: 700; line-height: 1.25; display: flex; align-items: center; justify-content: center; text-align: center; z-index: 2; }
.blase.leer { min-height: 24mm; }
.blase.leer::before { content: ""; position: absolute; left: 6mm; right: 6mm; top: 50%; border-bottom: .3mm dashed #888; }
.blase::after { content: ""; position: absolute; bottom: -5.2mm; width: 8mm; height: 8mm; background: #fff; border-right: .7mm solid #111; border-bottom: .7mm solid #111; transform: skewX(30deg) rotate(45deg); }
.blase.l::after { left: 8mm; } .blase.r::after { right: 8mm; transform: skewX(-30deg) rotate(45deg); }
.blase.ol::after, .blase.or::after { bottom: auto; top: -5.2mm; transform: skewX(-30deg) rotate(225deg); }
.blase.ol::after { left: 8mm; } .blase.or::after { right: 8mm; transform: skewX(30deg) rotate(225deg); }
.schreib { flex: 1; min-height: 20mm; margin: 2mm 4mm 2mm; background: repeating-linear-gradient(to bottom, transparent 0 10.6mm, #6f8f80 10.6mm 10.9mm); }
.schreib-l { margin: 3mm 4mm 0; font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; color: #3d6b56; font-weight: 700; }
.cover { background: #0c3a2b; color: #fff; justify-content: center; align-items: center; text-align: center; }
.cover::before, .cover::after { border-color: #fff; }
.cover .ar { color: #fff; font-size: 48pt; }
.cover h1 { font-size: 40pt; font-weight: 800; margin: 0; line-height: 1.1; }
.cover .sub { font-size: 17pt; margin-top: 4mm; }
.cover .rahmen { width: 130mm; height: 95mm; border-radius: 65mm 65mm 4mm 4mm; margin: 10mm auto; padding: 8mm; background: #fff; }
.cover .verlag { position: absolute; bottom: 18mm; left: 0; right: 0; font-size: 11pt; letter-spacing: .2em; text-transform: uppercase; }
.feld { border-bottom: .4mm solid #0c3a2b; height: 12mm; margin: 2mm 0; }
.liste { font-size: 14pt; line-height: 1.6; margin: 4mm 6mm 0; }
'''

def blase(b):
    x, y, w, t, schwanz = b
    leer = '' if t else ' leer'
    return f'<div class="blase {schwanz}{leer}" style="left:{x}%;top:{y}%;width:{w}mm">{t}</div>'

def seite(i, s):
    bild, titel, ar, text, blasen, frage = s
    return f'''<section class="seite">
  <div class="kopf"><div class="kreis">{i}</div><div><div class="klein">Geschichte {i} von {len(SEITEN)}</div><h1>{titel}</h1></div></div>
  <div class="ar">{ar}</div>
  <div class="bild">{BILDER[bild]}{''.join(blase(b) for b in blasen)}</div>
  <p class="text">{text}</p>
  <div class="frage">{frage}</div>
  <div class="schreib-l">Das habe ich gelernt</div>
  <div class="schreib"></div>
</section>'''

def main():
    teile = [f'''<section class="seite cover">
  <div class="ar">قَصَصُ الْأَنْبِيَاءِ</div>
  <h1>Die Geschichten<br>der Propheten</h1>
  <div class="sub">Mein Malbuch mit Sprechblasen</div>
  <div class="rahmen">{BILDER['arche']}</div>
  <div class="sub" style="font-size:14pt">Dieses Malbuch gehört:</div>
  <div style="width:110mm;margin:6mm auto 0;border-bottom:.5mm solid #fff;height:10mm"></div>
  <div class="verlag">DEEN Bildungszentrum e.V.</div>
</section>
<section class="seite">
  <div class="kopf"><div><div class="klein">Für Eltern und Lehrer</div><h1>So benutzt du dieses Malbuch</h1></div></div>
  <p class="text">Dieses Malbuch begleitet die Reihe „Die Geschichten der Propheten“. Auf jeder Seite steht eine kurze Geschichte zum Vorlesen, ein Bild zum Ausmalen und eine Aufgabe.</p>
  <p class="text">In den <b>Sprechblasen</b> sprechen nur Tiere und Dinge, zum Beispiel die Ameise, der Wiedehopf oder die Sonne. Leere Sprechblasen darf Ihr Kind selbst füllen: Was würde das Tier oder das Ding sagen?</p>
  <p class="text">Die Propheten, ihre Familien und die Gefährten werden <b>nicht gezeichnet</b>. Aus Respekt vor ihnen zeigen wir nur die Orte, die Natur und die Tiere aus ihren Geschichten. Die Geschichten folgen dem Qurʾān und der authentischen Sunna, erzählt nach Ibn Kaṯīr.</p>
  <p class="text">Sprechen Sie beim Malen über die Geschichte und fragen Sie: Was lernen wir daraus? Am Ende des Heftes gibt es eine Seite für die Lieblingsgeschichte und eine Urkunde.</p>
  <div class="bild" style="flex:none;height:105mm;margin-top:8mm">{BILDER['palme']}</div>
</section>
''']
    teile += [seite(i, s) for i, s in enumerate(SEITEN, 1)]
    teile.append(f'''<section class="seite">
  <div class="kopf"><div class="kreis">★</div><div><div class="klein">Jetzt bist du dran</div><h1>Meine Lieblingsgeschichte</h1></div></div>
  <p class="text">Welche Geschichte hat dir am besten gefallen? Male einen Ort, ein Tier oder einen Gegenstand aus dieser Geschichte. Denk daran: Wir malen keine Propheten.</p>
  <div class="bild" style="margin-top:4mm"></div>
  <p class="text">Meine Lieblingsgeschichte ist die Geschichte von</p>
  <div class="feld" style="margin:0 4mm"></div>
  <p class="text">Das habe ich daraus gelernt:</p>
  <div class="feld" style="margin:0 4mm"></div>
</section>
<section class="seite" style="justify-content:center;text-align:center">
  <div class="ar" style="font-size:42pt">بَارَكَ اللَّهُ فِيكَ</div>
  <h1 style="font-size:40pt;color:#0c3a2b;margin:0">Urkunde</h1>
  <p class="text" style="font-size:18pt;text-align:center">Hiermit bestätigen wir, dass</p>
  <div class="feld" style="margin:4mm 30mm"></div>
  <p class="text" style="font-size:18pt;text-align:center">alle {len(SEITEN)} Geschichten der Propheten<br>gehört, ausgemalt und erzählt hat.</p>
  <div class="bild" style="flex:none;height:75mm;margin:8mm 45mm;border:none">{svg(kaaba(50, 20, 1.0))}</div>
  <div class="frage" style="justify-content:space-between;margin:10mm 20mm 0;font-weight:400"><span>Datum: ____________</span><span>Lehrer/in: ________________</span></div>
  <p class="text" style="text-align:center;margin-top:12mm;font-size:11pt;letter-spacing:.2em;text-transform:uppercase;color:#3d6b56">DEEN Bildungszentrum e.V.</p>
</section>''')
    html = '<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Die Geschichten der Propheten – Malbuch</title><style>' + CSS.replace('.frage::before { content: "✎"; font-size: 15pt; }', '') + '</style></head><body>' + ''.join(teile) + '</body></html>'
    ziel = H / 'malbuch.html'
    ziel.write_text(html)
    subprocess.run(['node', str(H.parent.parent / 'build.cjs'), str(ziel)], check=True)
    print('ok')

main()
