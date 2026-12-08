# NÖ Ski Alpin – Regeln für Claude

Diese Datei gilt für jede Claude-Sitzung, die in diesem Repository arbeitet. Das Repository ist öffentlich: niemals Codes, Passwörter, Fotos oder E-Mail-Adressen hier ablegen.

## Protokoll und Anleitung aktuell halten (Wunsch Thomas, 8.12.2026)

Wird etwas an der Einrichtung oder den Einstellungen der App geändert, muss das in derselben Sitzung auch dokumentiert werden:

- **Protokoll** (`docs/Protokoll.pdf`): Jede Änderung an Verwaltung und Einstellungen bekommt einen Eintrag mit Datum, Uhrzeit, Schritt und Ergebnis. Dazu zählen geplante Aufgaben (anlegen, ändern, pausieren, löschen, Zeitplan, Auftragstext, Modell), Zugriffe und Repository, Firebase-Einstellungen und Regeln, Rollen und Anmeldung, Dateien und Speicherorte sowie Änderungen am Protokoll selbst. Neueste Einträge stehen oben, alte bleiben erhalten. Offene Punkte später nachtragen.
- **Anleitung** (`docs/Handbuch.pdf`): Stimmt durch die Änderung eine Aussage im Handbuch nicht mehr (z. B. Zeitplan, Speicherorte, Dateien, Rollen, Ablauf der Aktualisierung), das Handbuch ebenfalls anpassen und den Stand (Datum) aktualisieren.
- Der Verweis in der App steht in `index.html` in der Ansicht `dokumente()`; die Beschreibung beim Protokoll nennt den jeweils letzten Eintrag.

Nicht ins Protokoll gehören die stündlichen Daten-Aktualisierungen (Ergebnisse, Rennen, Statistik); die stehen in `APP_LOG` in `index.html` (Info-Button „i“).

## Protokoll erzeugen

`docs/protokoll.py` ist die Quelle des Protokolls (ReportLab, Schrift DejaVu Sans). Neuen Eintrag im Skript oben ergänzen, „Stand“ anpassen, dann:

    python3 docs/protokoll.py docs/Protokoll.pdf

Das PDF danach ansehen (z. B. mit `pdftoppm`) und zusammen mit dem Skript committen. Für das Handbuch liegt keine Quelldatei im Repository; bei Änderungen im gleichen Stil neu aufbauen und die Quelle als `docs/handbuch.py` ablegen.

## Stündliche Aufgabe

Der stündliche Lauf ändert nur die im Auftragstext genannten Zeilen in `index.html` und fasst `docs/`, `CLAUDE.md` und andere Dateien nicht an. Er führt kein Protokoll in `docs/`, sondern schreibt `APP_LOG`.
