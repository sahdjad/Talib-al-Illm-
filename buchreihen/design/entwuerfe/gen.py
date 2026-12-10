# Erzeugt 10 Layout-Entwürfe (Cover + Innenseite) als HTML.
import pathlib
HERE = pathlib.Path(__file__).parent

BASE = """
@font-face{font-family:Cormorant;src:url(../fonts/CormorantGaramond-500.ttf);font-weight:400}
@font-face{font-family:Cormorant;src:url(../fonts/CormorantGaramond-600.ttf);font-weight:600}
@font-face{font-family:Cormorant;src:url(../fonts/CormorantGaramond-700.ttf);font-weight:700}
@font-face{font-family:Cormorant;src:url(../fonts/CormorantGaramond-500i.ttf);font-style:italic}
@font-face{font-family:Garamond;src:url(../fonts/EBGaramond-400.ttf);font-weight:400}
@font-face{font-family:Garamond;src:url(../fonts/EBGaramond-500.ttf);font-weight:500}
@font-face{font-family:Garamond;src:url(../fonts/EBGaramond-600.ttf);font-weight:600}
@font-face{font-family:Garamond;src:url(../fonts/EBGaramond-700.ttf);font-weight:700}
@font-face{font-family:Garamond;src:url(../fonts/EBGaramond-400i.ttf);font-style:italic}
@font-face{font-family:Mushaf;src:url(../fonts/AmiriQuran-400.ttf)}
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--g:#0f4a35;--g2:#1d5c43;--gh:#edf3ef;--gl:#bfd5c7;--txt:#1d1d1b}
body{font-family:Garamond,serif;color:var(--txt);font-size:10.2pt;line-height:1.38;
 font-variant-numeric:oldstyle-nums;hyphens:auto;-webkit-print-color-adjust:exact}
.page{width:148mm;height:210mm;position:relative;overflow:hidden;break-after:page;background:#fff}
.ar,.arz,.ar-in{font-family:Mushaf;direction:rtl;font-variant-numeric:normal}
.ar-in{font-size:1.15em}
.cover{display:flex;flex-direction:column;align-items:center;text-align:center}
.cover h1{font-family:Cormorant;font-weight:600}
.cover .saw,.saw{font-family:Mushaf;font-size:.8em}
.cover h1{hyphens:none}
.cover .ar{padding-bottom:2.5mm}
.innen .kopf{position:absolute;top:8mm;left:14mm;right:14mm;display:flex;justify-content:space-between;
 font-family:Cormorant;font-size:8.5pt;letter-spacing:.06em;color:var(--g2)}
.innen .fuss{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-family:Cormorant;font-size:9pt;color:var(--g2)}
.innen .inhalt{position:absolute;top:15mm;left:14mm;right:14mm;bottom:14mm;text-align:justify}
p{margin:0 0 1.6mm}
.kap{text-align:center;margin-bottom:3mm}
.kap .nr{font-family:Cormorant;font-size:9pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g2)}
.kap h1{font-family:Cormorant;font-weight:600;font-size:21pt;line-height:1.05;color:var(--g);margin:1mm 0}
.kap .ar{font-size:15pt;color:var(--g2);line-height:1.6}
.kap .q{font-style:italic;font-size:8.5pt;color:#555}
h2{font-family:Cormorant;font-weight:700;font-size:13pt;color:var(--g);margin:2.6mm 0 1.2mm;break-after:avoid}
h2 .n{margin-right:1.5mm}
.lp{font-weight:600;color:var(--g2);font-size:.92em;margin-right:.8mm}
.formel{text-align:center;margin:1.5mm 0 2mm}
.formel .arz{display:block;font-size:20pt;color:var(--g);line-height:1.4}
.formel .um{font-style:italic;font-size:9.5pt}
.formel .de{font-size:9.5pt;color:#444}
.box{break-inside:avoid;margin:2.2mm 0;padding:2.2mm 3.2mm 2mm}
.box .lab{font-family:Cormorant;font-weight:700;font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;color:var(--g2);margin-bottom:.8mm}
.box .arz{text-align:center;font-size:13pt;line-height:1.75;color:var(--g);text-wrap:balance}
.box .ue{font-style:italic;text-align:center;margin:.5mm 0}
.box .qu{text-align:right;font-size:8pt;color:#555;font-style:italic}
.box p:last-child{margin-bottom:0}
.merke p{margin:0}
.deko,.deko2,.deko3{display:none}
"""

COVER = """
<div class="page cover">
 <div class="deko"></div><div class="deko2"></div><div class="deko3"></div>
 <div class="reihe">Fiqh des Gebets</div>
 <div class="ar">صِفَةُ صَلَاةِ النَّبِيِّ ﷺ</div>
 <h1>Das Gebet des Propheten <span class="saw">ﷺ</span></h1>
 <div class="sub">nach der Beschreibung von Šayḫ al-Albānī <span class="ar-in">رحمه الله</span></div>
 <div class="stufe">Oberstufe · Klasse 5–6</div>
 <div class="verlag">DEEN Bildungszentrum e.V.</div>
</div>
"""

INNEN = """
<div class="page innen">
 <div class="deko"></div><div class="deko2"></div><div class="deko3"></div>
 <div class="kopf"><span>Das Gebet des Propheten <span class="saw">ﷺ</span></span><span>Oberstufe · Klasse 5–6</span></div>
 <div class="inhalt">
  <header class="kap">
   <div class="nr"><span class="w">Kapitel</span> <span class="z">4</span></div>
   <h1>Absicht und Takbīr</h1>
   <div class="ar">النِّيَّةُ وَالتَّكْبِيرُ</div>
   <div class="q">al-Albānī, Talḫīṣ Ṣifat aṣ-Ṣalāh · Lehrpunkte 28–32</div>
  </header>
  <h2><span class="n">A</span>Die Absicht (an-Niyya)</h2>
  <p><span class="lp">(28)</span>Wer beten will, muss im Herzen die Absicht haben, <b>dieses bestimmte Gebet</b> zu verrichten. Sie mit der Zunge laut auszusprechen, ist eine Neuerung, die der Sunna widerspricht. Grundlage ist der Hadith <span class="ar-in">إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ</span> – „Die Taten sind nur entsprechend den Absichten“ (al-Buḫārī 1, Muslim 1907).</p>
  <h2><span class="n">B</span>Der Takbīr</h2>
  <p><span class="lp">(29)</span>Der Betende beginnt das Gebet mit der Aussage „Allāhu akbar“. <b>Dies ist eine Säule.</b></p>
  <div class="formel"><span class="arz">اللهُ أَكْبَرُ</span><span class="um">Allāhu akbar</span> · <span class="de">„Allah ist größer.“</span></div>
  <div class="box beleg"><div class="lab">Beleg</div>
   <div class="arz">مِفْتَاحُ الصَّلَاةِ الطُّهُورُ، وَتَحْرِيمُهَا التَّكْبِيرُ، وَتَحْلِيلُهَا التَّسْلِيمُ</div>
   <p class="ue">„Der Schlüssel zum Gebet ist die Reinigung; in das Gebet tritt man mit dem Takbīr ein und verlässt es mit dem Taslīm.“</p>
   <div class="qu">Abū Dāwūd 61 · at-Tirmiḏī 3 · Ibn Māǧah 275</div></div>
  <p>Das Wort <span class="ar-in">تَحْرِيمُهَا</span> zeigt: Erst mit dem Takbīr tritt man in das Gebet ein. <span class="lp">(30)</span>Seine Stimme erhebt er dabei nur, wenn er Imam ist. <span class="lp">(31)</span>Der Muʾaḏḏin darf den Takbīr des Imams laut wiederholen, wenn es nötig ist. <span class="lp">(32)</span>Wer dem Imam folgt, spricht den Takbīr erst, nachdem der Imam ihn beendet hat.</p>
  <div class="box merke"><div class="lab">Merke</div><p>Die Absicht ist im Herzen, nicht auf der Zunge. Der Takbīr „Allāhu akbar“ ist eine Säule: ohne ihn kein Gebet.</p></div>
 </div>
 <div class="fuss">27</div>
</div>
"""

V = {}

V["01-klassisch"] = ("Klassisch mit Doppelrahmen", """
.cover{padding:30mm 18mm}
.cover .deko{display:block;position:absolute;inset:9mm;border:.5mm solid var(--g)}
.cover .deko2{display:block;position:absolute;inset:10.6mm;border:.2mm solid var(--g)}
.cover .reihe{font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:9pt;color:var(--g2)}
.cover .ar{font-size:34pt;color:var(--g);margin:22mm 0 6mm;line-height:1.5}
.cover h1{font-size:25pt;color:var(--g);line-height:1.1}
.cover .sub{font-style:italic;font-size:10.5pt;margin-top:3mm;color:#333}
.cover .stufe{margin-top:8mm;padding-top:3mm;border-top:.3mm solid var(--g);font-family:Cormorant;font-size:11pt;letter-spacing:.15em;text-transform:uppercase;color:var(--g2)}
.cover .verlag{position:absolute;bottom:20mm;font-family:Cormorant;font-size:10pt;letter-spacing:.1em;color:var(--g2)}
.innen .kopf{border-bottom:.2mm solid var(--g);padding-bottom:1mm}
.kap{border-bottom:.2mm solid var(--g);padding-bottom:2mm}
.beleg{border:.25mm solid var(--g2)}
.merke{border-top:.5mm double var(--g);border-bottom:.5mm double var(--g);border-top-style:double;border-width:.8mm 0;padding-left:0;padding-right:0}
""")

V["02-gruenes-band"] = ("Grünes Band", """
.cover{justify-content:flex-start;padding-top:20mm}
.cover .deko{display:block;position:absolute;left:0;right:0;top:62mm;height:62mm;background:var(--g)}
.cover .reihe{font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:9.5pt;color:var(--g2)}
.cover .ar{position:absolute;top:62mm;height:62mm;left:0;right:0;display:flex;align-items:center;justify-content:center;font-size:36pt;color:#fff}
.cover h1{margin-top:112mm;font-size:24pt;color:var(--g);line-height:1.1;padding:0 15mm}
.cover .sub{font-style:italic;margin-top:2mm}
.cover .stufe{margin-top:5mm;font-family:Cormorant;font-weight:700;font-size:10pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g2)}
.cover .verlag{position:absolute;bottom:12mm;font-size:9pt;color:#555}
.innen .kopf{display:none}
.innen .deko{display:block;position:absolute;left:0;right:0;top:0;height:40mm;background:var(--g)}
.innen .inhalt{top:9mm}
.kap{color:#fff;height:31mm;margin-bottom:4mm}
.kap .nr,.kap h1,.kap .ar{color:#fff}.kap .q{color:#d6e6dc}
.kap .ar{line-height:1.4}
h2{border-left:1.2mm solid var(--g);padding-left:2mm}
h2 .n{color:var(--g2)}
.beleg{background:var(--gh)}
.merke{background:var(--g);color:#fff}.merke .lab{color:#cfe3d6}
""")

V["03-tiefgruen-pur"] = ("Tiefgrün pur", """
.cover{background:var(--g);color:#fff;justify-content:center;padding:0 18mm}
.cover .reihe{font-family:Cormorant;letter-spacing:.35em;text-transform:uppercase;font-size:9pt;opacity:.8}
.cover .ar{font-size:38pt;margin:10mm 0 8mm;line-height:1.5}
.cover h1{font-size:24pt;line-height:1.1;font-weight:400}
.cover .sub{font-style:italic;font-size:10pt;opacity:.85;margin-top:3mm}
.cover .stufe{margin-top:10mm;font-family:Cormorant;font-size:10pt;letter-spacing:.25em;text-transform:uppercase}
.cover .stufe::before{content:"";display:block;width:14mm;height:.3mm;background:#fff;margin:0 auto 4mm;opacity:.7}
.cover .verlag{position:absolute;bottom:14mm;font-family:Cormorant;font-size:9.5pt;letter-spacing:.1em;opacity:.8}
.kap{text-align:left}
.kap h1{font-weight:400;font-size:23pt}
.innen .kopf{color:#888}
.beleg{background:#f3f6f4}
.merke{border-left:.6mm solid var(--g);padding:.5mm 0 .5mm 3mm}
""")

V["04-seitenleiste"] = ("Grüne Seitenleiste", """
.cover{align-items:flex-start;text-align:left;padding:28mm 14mm 0 46mm}
.cover .deko{display:block;position:absolute;left:0;top:0;bottom:0;width:34mm;background:var(--g)}
.cover .verlag{position:absolute;left:17mm;bottom:16mm;transform-origin:left bottom;transform:rotate(-90deg) translateY(4mm);white-space:nowrap;color:#fff;font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:9pt}
.cover .reihe{font-family:Lato;font-weight:700;font-size:8pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g2)}
.cover .ar{font-size:30pt;color:var(--g);margin:34mm 0 4mm;align-self:stretch;text-align:right;line-height:1.5}
.cover h1{font-size:28pt;line-height:1.05;color:var(--g)}
.cover .sub{font-style:italic;margin-top:4mm;font-size:10pt}
.cover .stufe{position:absolute;bottom:16mm;left:46mm;font-family:Lato;font-weight:700;font-size:9pt;letter-spacing:.1em;color:#fff;background:var(--g2);padding:1.5mm 3mm}
.innen .deko{display:block;position:absolute;right:0;top:0;bottom:0;width:5mm;background:var(--g)}
.innen .deko2{display:block;position:absolute;right:0;top:20mm;width:10mm;height:14mm;background:var(--g);color:#fff}
.innen .deko2::after{content:"4";position:absolute;left:2mm;top:2.5mm;font-family:Lato;font-weight:700;font-size:14pt;color:#fff}
.innen .inhalt,.innen .kopf{right:16mm}
.kap{text-align:left}
.kap .nr{font-family:Lato;font-weight:700;font-size:7.5pt}
h2{font-family:Lato;font-size:10.5pt;font-weight:700}
h2 .n{display:inline-block;background:var(--g);color:#fff;width:5mm;text-align:center;margin-right:2mm}
.box .lab{font-family:Lato;font-size:7pt}
.beleg{background:var(--gh);border-left:1mm solid var(--g)}
.merke{border:.3mm solid var(--g)}
""")

V["05-modern"] = ("Modern, serifenlos", """
body{font-family:Lato,sans-serif;font-size:9.4pt;line-height:1.42;font-variant-numeric:normal}
.cover{align-items:flex-start;text-align:left;padding:16mm 14mm}
.cover .deko{display:block;position:absolute;left:0;right:0;bottom:0;height:98mm;background:var(--g)}
.cover .reihe{font-weight:700;font-size:8pt;letter-spacing:.25em;text-transform:uppercase;color:var(--g2)}
.cover .ar{align-self:flex-end;font-size:40pt;color:var(--g);margin-top:16mm;line-height:1.4}
.cover h1{font-family:Lato;font-weight:700;position:absolute;top:122mm;left:14mm;right:14mm;color:#fff;font-size:24pt;line-height:1.1}
.cover .sub{position:absolute;top:156mm;left:14mm;right:20mm;color:#d4e5da;font-size:9.5pt}
.cover .stufe{position:absolute;top:176mm;left:14mm;color:#fff;font-weight:700;font-size:9pt;letter-spacing:.12em;text-transform:uppercase;border:.3mm solid #fff;padding:1.4mm 3mm}
.cover .verlag{position:absolute;right:14mm;bottom:12mm;color:#d4e5da;font-size:8pt}
.innen .kopf{font-family:Lato;font-size:7.5pt;color:#777}
.kap{text-align:left;display:grid;grid-template-columns:20mm 1fr;column-gap:3mm}
.kap .nr{grid-row:1/4;font-family:Lato;font-weight:300;font-size:40pt;line-height:1;color:var(--g);letter-spacing:0}
.kap .nr .w{display:none}.kap .nr .z::before{content:"0"}
.kap h1{font-family:Lato;font-weight:700;font-size:16pt;margin:0}
.kap .ar{text-align:left;font-size:13pt;line-height:1.5}
.kap .q{grid-column:2;font-size:7.5pt}
h2{font-family:Lato;font-size:10.5pt;font-weight:700}
h2 .n{display:inline-block;width:5mm;height:5mm;border-radius:50%;background:var(--g);color:#fff;text-align:center;font-size:8pt;line-height:5mm;vertical-align:1px}
.box .lab{font-family:Lato;font-size:7pt}
.lp{font-size:.85em}
.beleg{border-left:1mm solid var(--g);background:#f4f7f5}
.box .ue{font-style:normal}
.merke{background:var(--g);color:#fff}.merke .lab{color:#bfe0cb}
""")

V["06-mushaf-rahmen"] = ("Mushaf-Rahmen", """
.cover{background:#fbfaf5;justify-content:center;padding:0 22mm}
.cover .deko{display:block;position:absolute;inset:10mm;border:1.4mm solid var(--g)}
.cover .deko2{display:block;position:absolute;inset:12.6mm;border:.25mm solid var(--g)}
.cover .deko3{display:block;position:absolute;left:30mm;right:30mm;top:52mm;height:50mm;border:.4mm solid var(--g);border-radius:25mm;box-shadow:0 0 0 1.4mm #fbfaf5,0 0 0 1.7mm var(--g)}
.cover .reihe{position:absolute;top:24mm;font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:9pt;color:var(--g2)}
.cover .ar{position:absolute;top:52mm;height:50mm;left:30mm;right:30mm;display:flex;align-items:center;justify-content:center;font-size:27pt;color:var(--g);line-height:1.5;padding:0 6mm}
.cover h1{margin-top:62mm;font-size:23pt;color:var(--g);line-height:1.1}
.cover .sub{font-style:italic;margin-top:3mm;font-size:10pt}
.cover .stufe{margin-top:7mm;font-family:Cormorant;font-weight:700;font-size:10pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g2)}
.cover .verlag{position:absolute;bottom:21mm;font-family:Cormorant;font-size:9.5pt;color:var(--g2)}
.innen{background:#fbfaf5}
.innen .deko{display:block;position:absolute;inset:7mm 9mm 9mm;border:.8mm solid var(--g)}
.innen .deko2{display:block;position:absolute;inset:8.4mm 10.4mm 10.4mm;border:.2mm solid var(--g)}
.innen .kopf{top:11mm;left:15mm;right:15mm;justify-content:center}
.innen .kopf span:last-child{display:none}
.innen .inhalt{top:17mm;left:15mm;right:15mm;bottom:15mm}
.innen .fuss{bottom:4mm}
.kap h1{font-size:20pt}
.beleg{border:.25mm solid var(--g);border-radius:2mm;background:#fff}
.merke{background:var(--gh);border-radius:2mm}
""")

V["07-bogen"] = ("Bogen (Mihrab)", """
.cover{background:var(--g);color:#fff;padding:0 18mm}
.cover .deko{display:block;position:absolute;left:24mm;right:24mm;top:24mm;height:105mm;border:.4mm solid #fff;border-radius:50mm 50mm 0 0;opacity:.9}
.cover .deko2{display:block;position:absolute;left:27mm;right:27mm;top:27mm;height:102mm;border:.2mm solid #fff;border-radius:47mm 47mm 0 0;opacity:.6}
.cover .reihe{position:absolute;top:58mm;left:0;right:0;font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:8.5pt;opacity:.85}
.cover .ar{position:absolute;top:70mm;left:30mm;right:30mm;font-size:30pt;line-height:1.5}
.cover h1{position:absolute;top:140mm;left:16mm;right:16mm;font-size:23pt;line-height:1.1}
.cover .sub{position:absolute;top:165mm;left:16mm;right:16mm;font-style:italic;font-size:10pt;opacity:.85}
.cover .stufe{position:absolute;top:177mm;left:0;right:0;font-family:Cormorant;font-size:10pt;letter-spacing:.2em;text-transform:uppercase}
.cover .verlag{position:absolute;bottom:10mm;left:0;right:0;font-size:8.5pt;opacity:.75}
.kap{position:relative;padding-top:1mm}
.kap .nr{display:inline-block;border:.3mm solid var(--g);border-bottom:none;border-radius:6mm 6mm 0 0;padding:1mm 4mm 0}
.kap h1{border-top:.3mm solid var(--g);padding-top:1.5mm}
h2 .n{display:inline-block;color:#fff;background:var(--g);width:5mm;text-align:center;border-radius:2.5mm 2.5mm 0 0}
.beleg{background:var(--gh);border-radius:6mm 6mm 0 0;border-top:.5mm solid var(--g)}
.merke{border:.3mm solid var(--g)}
""")

V["08-geometrie"] = ("Geometrisches Band", """
.cover{justify-content:center;padding:0 16mm}
.cover .deko{display:block;position:absolute;left:0;right:0;top:0;height:30mm;background:url(muster.svg) repeat;background-size:10mm;border-bottom:1mm solid var(--g)}
.cover .deko2{display:block;position:absolute;left:0;right:0;bottom:0;height:30mm;background:url(muster.svg) repeat;background-size:10mm;border-top:1mm solid var(--g)}
.cover .reihe{font-family:Cormorant;letter-spacing:.3em;text-transform:uppercase;font-size:9pt;color:var(--g2)}
.cover .ar{font-size:34pt;color:var(--g);margin:6mm 0 4mm;line-height:1.5}
.cover h1{font-size:24pt;color:var(--g);line-height:1.1}
.cover .sub{font-style:italic;margin-top:3mm;font-size:10pt}
.cover .stufe{margin-top:6mm;background:var(--g);color:#fff;font-family:Cormorant;font-weight:600;font-size:10pt;letter-spacing:.15em;text-transform:uppercase;padding:1.5mm 5mm}
.cover .verlag{position:absolute;bottom:36mm;font-family:Cormorant;font-size:9.5pt;color:var(--g2)}
.innen .deko{display:block;position:absolute;left:0;right:0;top:0;height:5mm;background:url(muster.svg) repeat-x;background-size:5mm;border-bottom:.4mm solid var(--g)}
.innen .kopf{top:8mm}
.innen .inhalt{top:15mm}
.kap h1{font-size:21pt}
.beleg{background:var(--gh);border-top:.4mm solid var(--g);border-bottom:.4mm solid var(--g)}
.merke{border:.3mm solid var(--g);position:relative}
""")

V["09-gelehrtenbuch"] = ("Gelehrtenbuch mit Randspalte", """
.cover{background:#fbfaf5;align-items:flex-start;text-align:left;padding:24mm 18mm}
.cover .reihe{font-family:Cormorant;font-style:italic;font-size:12pt;color:var(--g2)}
.cover .ar{align-self:stretch;text-align:right;font-size:44pt;color:var(--g);margin:18mm 0 4mm;line-height:1.35}
.cover h1{font-size:22pt;color:var(--g);line-height:1.1;border-top:.3mm solid var(--g);padding-top:4mm;align-self:stretch}
.cover .sub{font-family:Cormorant;font-style:italic;font-size:12pt;margin-top:2mm}
.cover .stufe{margin-top:auto;font-family:Cormorant;font-weight:700;font-size:10pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g2)}
.cover .verlag{margin-top:1mm;font-family:Cormorant;font-size:10pt}
.cover .deko{display:block;position:absolute;left:0;right:0;bottom:0;height:7mm;background:var(--g)}
.innen .inhalt{left:30mm;right:12mm}
.innen .kopf{left:30mm;right:12mm;font-style:italic}
.innen .deko{display:block;position:absolute;left:26mm;top:15mm;bottom:14mm;border-left:.2mm solid var(--gl)}
.kap{text-align:left}
p .lp:not(:first-child){position:static;font-family:Garamond;font-size:.92em;width:auto}
.kap .nr{font-size:8pt}
.lp{position:absolute;left:-16mm;width:12mm;text-align:right;font-family:Cormorant;font-weight:700;font-size:10pt}
p{position:relative}
h2{position:relative}
h2 .n{position:absolute;left:-16mm;width:12mm;text-align:right;color:var(--g2)}
.beleg{border-top:.3mm solid var(--g);border-bottom:.3mm solid var(--g);padding-left:0;padding-right:0}
.merke{background:var(--gh)}
""")

V["10-schulbuch"] = ("Schulbuch, freundlich", """
body{font-size:10pt}
.cover{background:var(--gh);padding:14mm;justify-content:center}
.cover .deko{display:block;position:absolute;left:12mm;right:12mm;top:58mm;bottom:58mm;background:#fff;border-radius:6mm;border:.5mm solid var(--g)}
.cover .reihe{position:relative;font-family:Lato;font-weight:700;font-size:8.5pt;letter-spacing:.2em;text-transform:uppercase;color:var(--g);position:absolute;top:24mm}
.cover .ar{position:relative;font-size:32pt;color:var(--g);margin:0 0 3mm;line-height:1.6}
.cover h1{position:relative;font-family:Lato;font-weight:700;font-size:20pt;color:var(--g);line-height:1.15;padding:0 6mm}
.cover .sub{position:relative;margin-top:3mm;font-size:10pt;padding:0 8mm}
.cover .stufe{position:absolute;right:18mm;top:44mm;width:26mm;height:26mm;border-radius:50%;background:var(--g);color:#fff;font-family:Lato;font-weight:700;font-size:7.5pt;display:flex;align-items:center;justify-content:center;padding:3mm;line-height:1.3}
.cover .verlag{position:absolute;bottom:18mm;font-family:Lato;font-weight:700;font-size:9pt;color:var(--g)}
.innen .deko{display:block;position:absolute;left:0;right:0;top:0;height:11mm;background:var(--g)}
.innen .kopf{top:4mm;color:#fff;font-family:Lato;font-size:7.5pt}
.innen .inhalt{top:16mm}
.innen .fuss{bottom:5mm}
.innen .fuss::before{content:"";}
.kap{text-align:left;background:var(--gh);border-radius:3mm;padding:2.5mm 4mm}
.kap .nr{font-family:Lato;font-weight:700;font-size:7.5pt}
.kap h1{font-family:Lato;font-weight:700;font-size:16pt}
.kap .ar{text-align:left;font-size:13pt;line-height:1.5}
h2{font-family:Lato;font-size:11pt}
h2 .n{display:inline-block;width:6mm;height:6mm;line-height:6mm;border-radius:1.5mm;background:var(--g);color:#fff;text-align:center;font-size:9pt}
.box{border-radius:3mm}
.box .lab{font-family:Lato;font-size:7pt}
.beleg{border:.4mm solid var(--g)}
.merke{background:#f6f2e4;border:.4mm dashed var(--g2)}
""")

if __name__=="__main__":
 for key, (name, css) in V.items():
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{name}</title>
<style>{BASE}{css}</style></head><body>{COVER}{INNEN}</body></html>"""
    (HERE / f"{key}.html").write_text(html)
print("ok")
