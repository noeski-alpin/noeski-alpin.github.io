# NÖ Ski Alpin – Hinweise für Claude

Gilt für jede Arbeit an dieser App. Auftraggeber: Thomas (LSV NÖ Ski Alpin). Immer auf Deutsch antworten.

## Wo die App liegt
- **Live-App:** https://noeski-alpin.github.io (GitHub Pages, Branch `main`, ca. 1–2 Min. nach jedem Push online).
- **Code:** dieses Repository `noeski-alpin/noeski-alpin.github.io`. Hauptdatei `index.html` (ganze App), dazu `fb.js` (Firebase-Verbindung), `oesv.js` (ÖSV/FIS-Kalender), `demo.js` (Test-Trainings), `photos.js` (leer), `manifest.json` + `icon-*.png` (Home-Bildschirm-Symbol), `docs/Handbuch.pdf`.
- **Datenbank:** Firebase-Projekt `noeski-alpin` (Firestore, Frankfurt, anonyme Anmeldung). Sammlungen: `app/accounts` (Zugänge, Passwörter), `app/ph-<id>` (Fotos), `calendar`, `notes`, `requests`.
- **Altes claude.ai-Artefakt** (Slug 7863aa88-…): wird NICHT mehr gepflegt. Nicht dort ändern und es dem Nutzer nicht mehr zeigen.

## Arbeitsweise
- Änderungen direkt in `index.html`, lokal mit Playwright testen (390 px und 1100 px), dann committen und auf `main` pushen.
- Zum Anschauen immer die **neue** App https://noeski-alpin.github.io im eingebauten Browser rechts öffnen – nie das alte Artefakt.
- Daten in Firestore (Zugänge, Fotos) über die geöffnete App im eingebauten Browser schreiben (`firebase.firestore()`), nicht über das Repo.

## Regeln
- Das Repository ist öffentlich: **niemals Passwörter/Codes, Fotos oder E-Mail-Adressen** ins Repo schreiben. Diese liegen nur in Firebase.
- Rollen: Administrator (alles), Präsident (alles sehen, nichts ändern), Trainer:in (eigene Gruppen), Athlet:in (nur ansehen + Notiz an Trainer).
- Login: Nachname (ohne Nachname: Vorname) + Passwort. Standard-Passwort 1234, beim ersten Login Pflicht zur Änderung (außer `admin` Michi und `admin2` Thomas).

## Automatik
- Geplante Claude-Aufgabe „NÖ Ski Alpin: Analyse & App-Aktualisierung (stündlich)“, Minute 43: aktualisiert nur Datenzeilen in `index.html` (RAW_PAST, RAW_ATH, RAW_FULL, RAW_SZ, RAW_WC, APP_META, APP_LOG) und pusht. Keinen anderen Code in diesen Zeilen ändern.

## Unterprojekt: Chaoten Cash (`chaoten-cash/`)
- Eigene, von NÖ Ski unabhängige Web-App von Thomas für seine Freundesgruppe: Rechnungen scannen (KI), Positionen aufteilen, Zahlungen rot/grün. Live: https://noeski-alpin.github.io/chaoten-cash/
- Alles in `chaoten-cash/index.html` (+ `manifest.json`, `icon-*.png`). Die stündliche NÖ-Aufgabe darf diesen Ordner nicht anfassen.
- Ohne Eintrag in `CONFIG` (Supabase-URL/Key) läuft die App im Demo-Modus (Daten nur im Browser). `?demo` erzwingt die Demo.
- Datenbank: eigenes Supabase-Projekt (NICHT Firebase `noeski-alpin`). SQL und KI-Scan-Funktion liegen in Thomas' Ordner „KI Claude Anthropixs/Rechnungen Freunde“, nicht im Repo.
- Keine IBANs, Startcodes, PINs oder Belegfotos ins Repo.
