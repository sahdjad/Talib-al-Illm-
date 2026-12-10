# DBZ-Buchreihen

Gemeinsames Designsystem und Inhalte für die neuen Unterrichtsbücher des DEEN Bildungszentrum e.V.
Gesamtplan: Claude Doc „DBZ Buchreihen: Analyse und Strukturplan“.

## Gestaltung

Je Stufe ein eigenes Thema auf gemeinsamer Basis (design/thema-*.css), alles grün-weiß: Oberstufe „Grünes Band“, Mittelstufe „Bogen“, Grundstufe „Seitenleiste mit Daumenregister“.

- **Cover:** je Stufe nach Thema (Band, Mihrab-Bogen, Seitenleiste); arabischer Titel in Mushaf-Schrift
- **Innen:** weißes Papier, Text und Überschriften in Source Sans 3 (klare Schulbuchschrift), Überschriften grün
- **Arabisch:** durchgehend in Mushaf-Schrift (Amiri Quran), keine Computerschrift
- **Kästen:** Beleg (hellgrün, Arabisch zentriert, Quelle rechts), Merke und Hefteintrag (Creme mit Goldrand), Meinungsverschiedenheit (weiß mit grüner Oberkante, nur Oberstufe), Aufgaben (weiß, grüner Rand), Wortschatz (Tabelle). Kästen brechen nie über eine Seite um.
- **Stufen:** gleiche Gestaltung; die Grundstufe hat größere Schrift (12,5 pt statt 10,2 pt), linksbündig
- **Formate:** Gebet und Sira A5 Hardcover; Arbeitshefte, Tajweed, Malbücher A4 Softcover (`@page size` in der CSS)

## Ordner

```
buchreihen/
  design/dbz-buch.css      Designsystem (Seiten, Cover, Kästen, Schriften)
  design/thema-*.css      Stufen-Themen; design/entwuerfe/ die 10 Layout-Entwürfe
  design/fonts/            Source Sans 3, Amiri, Amiri Quran (SIL Open Font License)
  assets/                  Logo, Abbildungen je Reihe
  gebet/musterkapitel/     Musterkapitel in drei Stufen (HTML + PDF)
  build.cjs                baut alle HTML-Dateien zu PDF
```

## Bauen

Benötigt Node.js und Playwright mit Chromium.

```bash
cd buchreihen
node build.cjs                                   # alle Musterkapitel
node build.cjs gebet/musterkapitel/oberstufe.html
```

Kolumnentitel stehen pro Buch im `<style>`-Block der HTML-Datei (`@page :left` / `:right`).

## Quellen

- Gebet: al-Albānī, *Talḫīṣ Ṣifat Ṣalāt an-Nabī ﷺ*, deutsche Ausgabe „Die kurzgefasste Beschreibung des Gebets des Propheten ﷺ“ (Eine Gruppe von Schülern des Wissens, 1446 n. H., ohne Copyright). Abbildungen 01–05 stammen aus dieser Ausgabe.
- Propheten und Sira (später): Ibn Kaṯīr, *Qiṣaṣ al-Anbiyāʾ*, Aḥmad an-Naǧǧār, Transkripte Lorenz Yusuf.
- Tajweed (später): Transkripte Arabic 101.

Offene Prüfpunkte: `gebet/musterkapitel/PRUEFPUNKTE.md`.
