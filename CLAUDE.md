# NÖ Ski Alpin – Hinweise für Claude

Gilt für jede Arbeit an dieser App. Auftraggeber: Thomas (LSV NÖ Ski Alpin). Immer auf Deutsch antworten.

## Wo die App liegt
- **Live-App:** https://noeski-alpin.github.io (GitHub Pages, Branch `main`, ca. 1–2 Min. nach jedem Push online).
- **Code:** dieses Repository `noeski-alpin/noeski-alpin.github.io`. Hauptdatei `index.html` (ganze App), dazu `fb.js` (Firebase-Verbindung), `oesv.js` (ÖSV/FIS-Kalender), `demo.js` (Test-Trainings), `photos.js` (leer), `manifest.json` + `icon-*.png` (Home-Bildschirm-Symbol), `docs/Handbuch.pdf`.
- **Datenbank:** Firebase-Projekt `noeski-alpin` (Firestore, Frankfurt, anonyme Anmeldung). Sammlungen: `app/accounts` (Zugänge, Passwörter), `app/ph-<id>` (Fotos), `calendar`, `notes`, `requests`.
- **Altes claude.ai-Artefakt** (Slug 7863aa88-…): wird NICHT mehr gepflegt. Nicht dort ändern und es dem Nutzer nicht mehr zeigen.

## Arbeitsweise
- Änderungen direkt in `index.html`, lokal mit Playwright testen (390 px und 1100 px), dann committen und auf `main` pushen.
- Bei jeder Code-Änderung `const APP_BUILD='…'` in `index.html` erhöhen (z. B. '2026-12-14a'): Geöffnete Apps (auch vom Home-Bildschirm) laden dann beim nächsten Öffnen automatisch neu. Die stündliche Aufgabe ändert APP_BUILD nicht.
- Zum Anschauen immer die **neue** App https://noeski-alpin.github.io im eingebauten Browser rechts öffnen – nie das alte Artefakt.
- Daten in Firestore (Zugänge, Fotos) über die geöffnete App im eingebauten Browser schreiben (`firebase.firestore()`), nicht über das Repo.

## Regeln
- Das Repository ist öffentlich: **niemals Passwörter/Codes, Fotos oder E-Mail-Adressen** ins Repo schreiben. Diese liegen nur in Firebase.
- Rollen: Administrator (alles), Präsident (alles sehen, nichts ändern), Trainer:in (eigene Gruppen), Athlet:in (nur ansehen + Notiz an Trainer).
- Login: Nachname (ohne Nachname: Vorname) + Passwort. Standard-Passwort 1234, beim ersten Login Pflicht zur Änderung (außer `admin` Michi und `admin2` Thomas).

## Automatik
- Geplante Claude-Aufgabe „NÖ Ski Alpin: Analyse & App-Aktualisierung (stündlich)“, Minute 43: aktualisiert nur Datenzeilen in `index.html` (RAW_PAST, RAW_ATH, RAW_FULL, RAW_SZ, RAW_WC, APP_META, APP_LOG) und pusht. Keinen anderen Code in diesen Zeilen ändern.

## Andere Apps von Thomas
- Eigene Web-Apps von Thomas (z. B. Chaoten Cash) liegen NICHT hier, sondern in der GitHub-Organisation `lerch-apps` (https://lerch-apps.github.io).

## Banner
- 4 Rennläufer:innen aus Google-Flow-Videos (Flow-Projekt „Alpine Ski Team Racers“, Green Screen, rote Ski, gelbe Schuhe und Stöcke): `skier-gsm.webp` Riesentorlauf Herr, `skier-gsf.webp` Riesentorlauf Dame (Veo 3.1 Lite), `skier-dh.webp` Abfahrt Herr in der Hocke, `skier-sl.webp` Slalom Dame (Omni 1.2 Flash). Je 190–192 Bilder, 10 Spalten, 234×120 px je Bild.
- Ablauf: abwechselnd der Reihe nach, mit 40 % Wahrscheinlichkeit fährt ein zweiter kleiner im Hintergrund mit. Riesentorlauf: ganze Szene genau einmal pro Querung (24 Bilder/s). Abfahrt: schnell (170 px/s), schräge Bahnen (links oben→rechts unten, links unten→rechts oben, vorne→hinten), leichtes Auf und Ab. Slalom: 30 Bilder/s, 105 px/s. Köpfe bleiben immer im Banner.
- Freistellung: KI-Maske (rembg isnet-general-use) + Green-Screen-Key; Skripte lagen im Arbeitsordner (key5.py, build3.py). Schneeflocken als Canvas im Code.
