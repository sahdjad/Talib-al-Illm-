# Verfeinerte Finalisten (Entwürfe 2, 4, 7): Cover + 2 Innenseiten.
import pathlib
from gen import BASE, COVER, INNEN, V, HERE

EXTRA = """
.cover .ar{padding-bottom:2.5mm}
.innen.folge .inhalt{top:15mm}
.text-bild{display:flex;gap:3mm;align-items:flex-start;break-inside:avoid}
.text-bild .t{flex:1}
.text-bild .b{width:30%;display:flex;gap:2mm}
figure{flex:1;text-align:center}
figure img{width:100%;mix-blend-mode:multiply}
figcaption{font-family:Cormorant;font-weight:700;font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;color:var(--g2)}
.ikhtilaf{border:.3mm solid var(--gl);border-top:.8mm solid var(--g)}
.ikhtilaf .frage{font-family:Cormorant;font-weight:700;font-size:11pt;color:var(--g);margin-bottom:.8mm}
.ikhtilaf table{width:100%;border-collapse:collapse;font-size:9pt;line-height:1.3}
.ikhtilaf td{padding:.7mm 1mm;border-bottom:.2mm solid var(--gl);vertical-align:top}
.ikhtilaf td:first-child{font-weight:600;width:32%;color:var(--g)}
.ikhtilaf .abw{font-size:9pt;margin-top:1mm}
.zwei{display:flex;gap:3mm;break-inside:avoid}
.zwei>.box{flex:1;margin:1.5mm 0}
.wort table{width:100%;border-collapse:collapse;font-size:9pt}
.wort td{padding:.4mm 0;border-bottom:.2mm solid var(--gl)}
.wort td.a{font-family:Mushaf;direction:rtl;font-size:12pt;color:var(--g);text-align:right;width:42%}
.wort td.u{font-style:italic;padding-left:2mm}
.aufg ol{padding-left:4.5mm;font-size:9.3pt;line-height:1.35}
.aufg li{margin-bottom:.6mm}
.aufg li::marker{color:var(--g);font-weight:700}
"""

FOLGE = """
<div class="page innen folge">
 <div class="deko"></div><div class="deko2"></div><div class="deko3"></div>
 <div class="kopf"><span>Das Gebet des Propheten <span class="saw">ﷺ</span></span><span>Oberstufe · Klasse 5–6</span></div>
 <div class="inhalt">
  <h2 style="margin-top:0"><span class="n">C</span>Das Heben der Hände</h2>
  <div class="text-bild">
   <div class="t"><p><span class="lp">(33)</span>Der Betende hebt seine Hände während des Takbīr, davor oder danach; all dies ist authentisch überliefert. <span class="lp">(34)</span>Er hebt sie mit ausgestreckten Fingern <span class="lp">(35)</span>bis zur Höhe der Schultern, manchmal sogar bis zur Höhe der Ohren. Das Berühren der Ohrläppchen mit dem Daumen hat dagegen keine Grundlage in der Sunna.</p></div>
   <div class="b"><figure><img src="../../assets/gebet/abb-01.png"><figcaption>Schultern</figcaption></figure><figure><img src="../../assets/gebet/abb-02.png"><figcaption>Ohren</figcaption></figure></div>
  </div>
  <div class="box beleg"><div class="lab">Beleg</div>
   <div class="arz">كَانَ رَسُولُ اللهِ ﷺ إِذَا قَامَ لِلصَّلَاةِ رَفَعَ يَدَيْهِ حَتَّى تَكُونَا حَذْوَ مَنْكِبَيْهِ، ثُمَّ كَبَّرَ</div>
   <p class="ue">„Wenn der Gesandte Allahs ﷺ zum Gebet aufstand, hob er seine Hände bis auf Höhe seiner Schultern; dann sprach er den Takbīr.“</p>
   <div class="qu">Ibn ʿUmar · al-Buḫārī 735, Muslim 390</div></div>
  <div class="box ikhtilaf"><div class="lab">Meinungsverschiedenheit</div>
   <div class="frage">Bis wohin hebt man die Hände?</div>
   <table>
    <tr><td>Mālik, aš-Šāfiʿī, Aḥmad</td><td>bis zu den Schultern, nach dem Hadith von Ibn ʿUmar</td></tr>
    <tr><td>Ḥanafiten</td><td>bis zu den Ohren, nach Mālik ibn al-Ḥuwayriṯ (Muslim 391)</td></tr>
    <tr><td>al-Albānī</td><td>beides ist Sunna: meistens das eine, manchmal das andere</td></tr>
   </table>
   <p class="abw"><b>Abwägung:</b> Beschreiben zwei authentische Berichte zwei Arten derselben Handlung, setzt man beide um.</p></div>
  <div class="zwei">
   <div class="box wort"><div class="lab">Wortschatz</div><table>
    <tr><td class="a">النِّيَّةُ</td><td class="u">an-Niyya</td><td>Absicht</td></tr>
    <tr><td class="a">التَّكْبِيرُ</td><td class="u">at-Takbīr</td><td>„Allāhu akbar“</td></tr>
    <tr><td class="a">رُكْنٌ</td><td class="u">Rukn</td><td>Säule</td></tr>
    <tr><td class="a">مَنْكِبٌ</td><td class="u">Mankib</td><td>Schulter</td></tr></table></div>
   <div class="box aufg"><div class="lab">Aufgaben</div><ol>
    <li>Wo ist der Ort der Absicht?</li>
    <li>Warum ist der Takbīr eine Säule? Nenne den Beleg.</li>
    <li>Zeige beide Arten, die Hände zu heben.</li></ol></div>
  </div>
 </div>
 <div class="fuss">28</div>
</div>
"""

FEIN = {
"02-gruenes-band": ("Finalist A · Grünes Band", """
.cover .deko3{display:block;position:absolute;left:14mm;right:14mm;top:66mm;bottom:auto;height:54mm;border-top:.25mm solid rgba(255,255,255,.45);border-bottom:.25mm solid rgba(255,255,255,.45)}
.cover .reihe{margin-top:8mm}
.innen.folge .deko{display:none}
.innen.folge .kopf{display:flex;border-bottom:.25mm solid var(--g);padding-bottom:1mm}
.innen.folge .inhalt{top:16mm}
.ikhtilaf{border-top-color:var(--g)}
"""),
"07-bogen": ("Finalist B · Bogen", """
.cover .deko3{display:block;position:absolute;left:24mm;right:24mm;top:129mm;height:0;border-top:.4mm solid #fff;opacity:.9}
.innen .kopf{border-bottom:.2mm solid var(--gl);padding-bottom:1mm}
.ikhtilaf{border-radius:0}
.wort,.aufg{border:.3mm solid var(--gl)}
"""),
"04-seitenleiste": ("Finalist C · Seitenleiste", """
.ikhtilaf .frage{font-family:Lato;font-size:9.5pt}
figcaption{font-family:Lato;font-size:6.5pt}
.wort,.aufg{border:.3mm solid var(--gl)}
"""),
}

for key, (name, fein) in FEIN.items():
    css = BASE + V[key][1] + EXTRA + fein
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{name}</title>
<style>{css}</style></head><body>{COVER}{INNEN}{FOLGE}</body></html>"""
    (HERE / f"final-{key}.html").write_text(html)
print("ok")
