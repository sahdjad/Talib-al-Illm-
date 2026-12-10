# Baut das Gebets-Malbuch (A4) "Mein Gebet – Schritt für Schritt".
import pathlib
H = pathlib.Path(__file__).parent

KAABA = '''<svg viewBox="0 0 300 260" width="100%" height="100%" fill="none" stroke="#111" stroke-width="3" stroke-linejoin="round">
  <polygon points="40,80 160,50 260,80 140,115"/>
  <polygon points="40,80 140,115 140,245 40,205"/>
  <polygon points="140,115 260,80 260,210 140,245"/>
  <polyline points="40,108 140,145 260,108"/>
  <polyline points="40,122 140,160 260,122"/>
  <rect x="185" y="150" width="32" height="62" transform="skewY(-16) translate(0,58)"/>
  <line x1="0" y1="250" x2="300" y2="250" stroke-width="2"/>
</svg>'''

SCHRITTE = [
  ("Ich drehe mich zur Qibla", "اسْتِقْبَالُ الْقِبْلَةِ", "Istiqbāl al-Qibla",
   "Ich stelle mich hin und schaue zur Kaʿba. Vor mir ist meine Sutra. In meinem Herzen weiß ich, welches Gebet ich bete.", None),
  ("Allāhu akbar", "اللهُ أَكْبَرُ", "Allāhu akbar – Allah ist größer",
   "Ich hebe meine Hände bis zu den Schultern oder bis zu den Ohren und sage: Allāhu akbar.", "abb-01"),
  ("Rechte Hand auf die linke", "وَضْعُ الْيُمْنَى عَلَى الْيُسْرَى", "Rechts auf links, auf die Brust",
   "Ich lege meine rechte Hand auf meine linke Hand. Die Hände liegen auf meiner Brust.", "abb-04"),
  ("Ich schaue auf meinen Platz", "الْفَاتِحَةُ", "Ich lese die Fātiḥa",
   "Ich schaue auf die Stelle, wo meine Stirn gleich den Boden berührt. Ich lese die Fātiḥa und sage Āmīn.", "abb-06"),
  ("Ich verbeuge mich", "سُبْحَانَ رَبِّيَ الْعَظِيمِ", "Subḥāna rabbiya-l-ʿaẓīm (3×)",
   "Meine Hände liegen auf den Knien. Mein Rücken ist gerade wie ein Tisch.", "abb-08"),
  ("Ich stehe wieder auf", "سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ", "Samiʿa-llāhu li-man ḥamidah – Rabbanā wa laka-l-ḥamd",
   "Ich richte mich auf, hebe die Hände und stehe ganz ruhig.", "abb-02"),
  ("Ich werfe mich nieder", "سُبْحَانَ رَبِّيَ الْأَعْلَى", "Subḥāna rabbiya-l-aʿlā (3×)",
   "Erst die Hände, dann die Knie. Stirn und Nase, Hände, Knie und Füße sind auf dem Boden. Hier bin ich Allah ganz nah.", "abb-10"),
  ("Ich sitze kurz", "رَبِّ اغْفِرْ لِي", "Rabbi-ġfir lī – Mein Herr, vergib mir",
   "Ich sitze auf meinem linken Fuß. Danach werfe ich mich noch einmal nieder.", "abb-11"),
  ("Ich sitze und bezeuge", "التَّحِيَّاتُ لِلَّهِ", "At-taḥiyyātu li-llāh …",
   "Nach zwei Rakʿāt sitze ich und sage den Tašahhud. Mein rechter Zeigefinger zeigt zur Qibla.", "abb-13"),
  ("Der letzte Tašahhud", "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ", "Allāhumma ṣalli ʿalā Muḥammad …",
   "Am Ende sitze ich auf der linken Seite. Ich sage den Tašahhud, die Segenswünsche und eine Bitte.", "abb-14"),
  ("Ich beende mein Gebet", "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ", "As-salāmu ʿalaykum wa raḥmatu-llāh",
   "Ich drehe meinen Kopf nach rechts und sage den Salām. Dann nach links. Mein Gebet ist fertig!", "abb-16"),
]

CSS = '''
@font-face { font-family: "Schrift"; src: url(../../design/fonts/Nunito-400.ttf); font-weight: 400; }
@font-face { font-family: "Schrift"; src: url(../../design/fonts/Nunito-700.ttf); font-weight: 700; }
@font-face { font-family: "Mushaf"; src: url(../../design/fonts/AmiriQuran-400.ttf); }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Schrift", "Mushaf"; color: #1b2a23; }
.seite { width: 210mm; height: 296.5mm; padding: 14mm 16mm 12mm; position: relative; break-after: page; overflow: hidden;
  display: flex; flex-direction: column; }
.seite::before { content: ""; position: absolute; inset: 7mm; border: 1.2mm solid #0c3a2b; border-radius: 6mm; }
.seite::after { content: ""; position: absolute; inset: 9.5mm; border: .3mm solid #0c3a2b; border-radius: 4.5mm; }
.kopf { display: flex; align-items: center; gap: 5mm; position: relative; z-index: 1; margin-top: 2mm; }
.kreis { width: 22mm; height: 22mm; border-radius: 50%; background: #0c3a2b; color: #fff; font: 700 30pt "Schrift";
  display: flex; align-items: center; justify-content: center; flex: none; }
.kopf h1 { font-size: 25pt; margin: 0; color: #0c3a2b; line-height: 1.1; }
.kopf .schritt { font-size: 10pt; letter-spacing: .15em; text-transform: uppercase; color: #3d6b56; font-weight: 700; }
.ar { font-family: "Mushaf"; direction: rtl; text-align: center; font-size: 34pt; line-height: 1.9; color: #0c3a2b; margin: 2mm 0 2mm; position: relative; z-index: 1; }
.um { text-align: center; font-size: 14pt; font-weight: 700; color: #3d6b56; margin: 0 0 3mm; position: relative; z-index: 1; }
.bild { flex: 1; min-height: 0; border: .5mm dashed #9bb8a8; border-radius: 4mm; margin: 0 4mm; padding: 6mm;
  display: flex; align-items: center; justify-content: center; position: relative; z-index: 1; }
.bild img, .bild svg { max-width: 100%; max-height: 100%; object-fit: contain; }
.text { font-size: 15pt; line-height: 1.45; margin: 4mm 4mm 0; position: relative; z-index: 1; }
.fuss { display: flex; justify-content: space-between; align-items: center; margin: 4mm 4mm 0; font-size: 11pt; color: #3d6b56; position: relative; z-index: 1; }
.haken { display: inline-block; width: 6mm; height: 6mm; border: .5mm solid #0c3a2b; border-radius: 1mm; vertical-align: middle; margin-right: 2mm; }
/* Cover */
.cover { background: #0c3a2b; color: #fff; justify-content: center; align-items: center; text-align: center; }
.cover::before, .cover::after { border-color: #fff; }
.cover .ar { color: #fff; font-size: 54pt; }
.cover h1 { font-size: 44pt; margin: 0; }
.cover .sub { font-size: 18pt; margin-top: 4mm; }
.cover .rahmen { width: 120mm; height: 95mm; border: .8mm solid #fff; border-radius: 60mm 60mm 4mm 4mm; margin: 10mm auto; padding: 10mm;
  display: flex; align-items: center; justify-content: center; background: #fff; }
.cover .verlag { position: absolute; bottom: 18mm; left: 0; right: 0; font-size: 11pt; letter-spacing: .2em; text-transform: uppercase; }
.feld { border-bottom: .4mm solid #0c3a2b; height: 12mm; margin: 2mm 0; }
table.plan { width: 100%; border-collapse: collapse; position: relative; z-index: 1; font-size: 13pt; }
table.plan th, table.plan td { border: .4mm solid #0c3a2b; height: 13mm; text-align: center; }
table.plan th { background: #0c3a2b; color: #fff; }
table.plan td:first-child { font-weight: 700; text-align: left; padding-left: 3mm; width: 32mm; }
'''

def seite_schritt(i, s):
    titel, ar, um, text, bild = s
    img = KAABA if bild is None else f'<img src="../../assets/gebet/{bild}.png" alt="">'
    return f'''<section class="seite">
  <div class="kopf"><div class="kreis">{i}</div><div><div class="schritt">Schritt {i} von {len(SCHRITTE)}</div><h1>{titel}</h1></div></div>
  <div class="ar">{ar}</div>
  <div class="um">{um}</div>
  <div class="bild">{img}</div>
  <p class="text">{text}</p>
  <div class="fuss"><span><span class="haken"></span>Ich habe das Bild ausgemalt.</span><span><span class="haken"></span>Ich kann es vormachen.</span></div>
</section>
'''

def main():
    teile = [f'''<section class="seite cover">
  <div class="ar">صَلَاتِي</div>
  <h1>Mein Gebet</h1>
  <div class="sub">Schritt für Schritt – zum Ausmalen</div>
  <div class="rahmen">{KAABA}</div>
  <div class="sub" style="font-size:14pt">Dieses Malbuch gehört:</div>
  <div style="width:110mm;margin:6mm auto 0;border-bottom:.5mm solid #fff;height:10mm"></div>
  <div class="verlag">DEEN Bildungszentrum e.V.</div>
</section>
<section class="seite">
  <div class="kopf"><div><div class="schritt">Für Eltern und Lehrer</div><h1>So benutzt du dieses Malbuch</h1></div></div>
  <p class="text">Der Prophet ﷺ hat gesagt: „Betet so, wie ihr mich beten seht.“ In diesem Heft lernt Ihr Kind das Gebet in {len(SCHRITTE)} Schritten, nach der Beschreibung von Šayḫ al-Albānī.</p>
  <p class="text">Auf jeder Seite steht ein Schritt: oben der arabische Satz, darunter die Aussprache, in der Mitte das Bild zum Ausmalen und unten ein kurzer Satz zum Vorlesen. Malen Sie gemeinsam, sprechen Sie die Worte zusammen und lassen Sie das Kind jeden Schritt vormachen. Dann kann es die Kästchen unten ankreuzen.</p>
  <p class="text">Am Ende des Heftes findet Ihr Kind einen Gebetsplan für eine Woche und eine Urkunde.</p>
  <div class="bild" style="flex:none;height:120mm;margin-top:8mm"><img src="../../assets/gebet/abb-12.png" alt=""></div>
</section>
''']
    teile += [seite_schritt(i, s) for i, s in enumerate(SCHRITTE, 1)]
    gebete = ["Faǧr", "Ẓuhr", "ʿAṣr", "Maġrib", "ʿIšāʾ"]
    tage = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
    zeilen = "".join(f"<tr><td>{g}</td>" + "<td></td>" * 7 + "</tr>" for g in gebete)
    teile.append(f'''<section class="seite">
  <div class="kopf"><div class="kreis"><svg viewBox="0 0 24 24" width="13mm" height="13mm"><polygon points="12,2 15,9 22,9.3 16.5,14 18.5,21 12,17 5.5,21 7.5,14 2,9.3 9,9" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg></div><div><div class="schritt">Jeden Tag</div><h1>Mein Gebetsplan</h1></div></div>
  <div class="ar">حَافِظُوا عَلَى الصَّلَوَاتِ</div>
  <p class="text" style="text-align:center;margin-top:0">Male für jedes Gebet, das du gebetet hast, einen Stern aus!</p>
  <div style="margin:6mm 4mm 0;position:relative;z-index:1">
  <table class="plan"><tr><th></th>{"".join(f"<th>{t}</th>" for t in tage)}</tr>{zeilen}</table>
  <p class="text" style="margin:6mm 0 2mm">Diese Woche habe ich so oft gebetet: <span style="display:inline-block;width:30mm;border-bottom:.4mm solid #0c3a2b"></span></p>
  <table class="plan"><tr><th></th>{"".join(f"<th>{t}</th>" for t in tage)}</tr>{zeilen}</table>
  </div>
</section>
<section class="seite" style="justify-content:center;text-align:center">
  <div class="ar" style="font-size:44pt">مَا شَاءَ اللَّهُ</div>
  <h1 style="font-size:40pt;color:#0c3a2b;margin:0;position:relative;z-index:1">Urkunde</h1>
  <p class="text" style="font-size:18pt;text-align:center">Hiermit bestätigen wir, dass</p>
  <div class="feld" style="margin:4mm 30mm;position:relative;z-index:1"></div>
  <p class="text" style="font-size:18pt;text-align:center">alle {len(SCHRITTE)} Schritte des Gebets gelernt hat<br>und das Gebet so beten kann,<br>wie der Prophet ﷺ gebetet hat.</p>
  <div class="bild" style="flex:none;height:70mm;margin:8mm 50mm;border:none">{KAABA}</div>
  <div class="fuss" style="margin:10mm 20mm 0"><span>Datum: ____________</span><span>Lehrer/in: ________________</span></div>
  <div class="fuss" style="justify-content:center;margin-top:12mm">DEEN Bildungszentrum e.V.</div>
</section>''')
    html = f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Mein Gebet – Malbuch</title><style>{CSS}</style></head><body>' + "".join(teile) + "</body></html>"
    (H/'gebet-malbuch.html').write_text(html)
    print("ok")

main()
