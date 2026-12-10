# DBZ-Buchreihen

Gemeinsame Druckvorlage und Inhalte für die neuen Unterrichtsbücher des DEEN Bildungszentrum e.V.
Analyse der bisherigen Bücher und Gesamtplan: Claude Doc „DBZ Buchreihen: Analyse und Strukturplan“.

## Aufbau

Vier Reihen, jede in denselben Stufen:

| Stufe | Klassen | Schrift |
| --- | --- | --- |
| Kinderband (Malbuch) | ca. 8–9 Jahre | groß, serifenlos |
| Grundstufe | 1–2 | Heros 11 pt |
| Mittelstufe | 3–4 | Pagella 10 pt |
| Oberstufe | 5–6 | Pagella 10 pt |

Reihen: Gebet, Tajweed, Propheten und Sira, Lesen und Schreiben.

Gestaltungsregeln (Entscheidungen des Herausgebers):
- Alle Bücher grün-weiß wie die bisherigen DBZ-Bücher: DEEN-Logo in der Kopfzeile, Überschriften als grünes Etikett. Keine eigenen Farben je Reihe oder Stufe.
- Arabisch durchgehend in Mushaf-Schrift (Amiri Quran), keine Computerschrift.
- Seiten kompakt füllen: Bilder neben dem Text, wenig Leerraum.
- Kästen brechen nie über eine Seite um.

Formate: Lese- und Wissensbücher (Gebet, Sira) A5 Hardcover; Arbeitshefte, Tajweed und Malbücher A4 Softcover.
Umschalten in der Treiberdatei mit `\def\Buchformat{a5}` bzw. `{a4}`.

## Ordner

```
buchreihen/
  styles/dbz-buchreihe.tex     Präambel: Format, Schriften, Kopfzeile mit Stufenmarke, Kästen
  styles/farben.tex            DEEN-Grundfarben, Reihen- und Stufenfarben, Kastenfarben
  styles/titelseite-muster.tex vorläufige Titelseite (Cover kommt zum Schluss)
  assets/                      Logo, Abbildungen je Reihe
  gebet/musterkapitel/         Musterkapitel „Der Takbīr und die Hände“ in drei Stufen
```

## Feste Kästen (in allen Büchern gleich)

`lernziel`, `merke`, `beleg{Quelle}`, `wortschatz` mit `\wort{arabisch}{Umschrift}{Bedeutung}`,
`aufgabe`, `hefteintrag`, `hinweis`; nur Oberstufe: `ikhtilaf{Frage}`, `israiliyyat`.
Dazu `\formel{arabisch}{Umschrift}{Übersetzung}`, `\lp{Nr}` für al-Albānīs Lehrpunkte, `\abb{Datei}{Breite}{Text}`.

## Bauen

Benötigt XeLaTeX, Amiri und Amiri Quran, TeX Gyre (Ubuntu: `texlive-xetex texlive-lang-arabic texlive-lang-german texlive-latex-extra texlive-fonts-recommended fonts-hosny-amiri`).

```bash
cd buchreihen/gebet/musterkapitel
xelatex gebet-oberstufe-musterkapitel.tex   # zweimal ausführen
```

## Quellen

- Gebet: al-Albānī, *Talḫīṣ Ṣifat Ṣalāt an-Nabī ﷺ*, deutsche Ausgabe „Die kurzgefasste Beschreibung des Gebets des Propheten ﷺ“ (Eine Gruppe von Schülern des Wissens, 1446 n. H., ohne Copyright). Abbildungen 01–05 stammen aus dieser Ausgabe.
- Propheten und Sira (später): Ibn Kaṯīr, *Qiṣaṣ al-Anbiyāʾ* (englische Ausgabe liegt vor), Aḥmad an-Naǧǧār, Transkripte Lorenz Yusuf.
- Tajweed (später): Transkripte Arabic 101.

Offene Prüfpunkte stehen in `gebet/musterkapitel/PRUEFPUNKTE.md`.
