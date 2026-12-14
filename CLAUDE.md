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

## Automatik (Thomas, 14.12.2026 – Datenverbrauch senken)
- Geplante Claude-Aufgabe „NÖ Ski Alpin: Analyse & App-Aktualisierung (7, 11, 13, 15, 16 Uhr)“ läuft **NUR noch 5× täglich**: Start 06:55, 10:55, 12:55, 14:55, 15:55 (Europe/Vienna), damit die Daten um ca. 7, 11, 13, 15 und 16 Uhr aktuell sind. **NICHT mehr stündlich** – nicht wieder auf stündlich stellen.
- Zusätzlich **nur auf Anfrage**: Bittet Thomas im Chat um eine Aktualisierung, die Aufgabe einmal sofort starten (fire_trigger). Sonst keine weiteren Läufe.
- Die Aufgabe ändert nur Datenzeilen in `index.html` (RAW_PAST, RAW_ATH, RAW_FULL, RAW_SZ, RAW_WC, APP_META, APP_LOG) und ggf. Datumsänderungen in `oesv.js`, dann push. Quellen per Shell (curl) – fis-ski.com, skizeit.at, noeski.at (mit www.) sind in Thomas' claude.ai-Einstellungen freigegeben; WebFetch funktioniert in unbeaufsichtigten Läufen nicht.
- Der Countdown in der Kopfzeile (`UPD_AT` in index.html) muss zu diesen Zeiten passen. Bei Zeitplanänderung beides ändern.
