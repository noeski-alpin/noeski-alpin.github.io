# Quelle des App-Handbuchs. Erzeugen:  python3 docs/handbuch.py docs/Handbuch.pdf
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
D='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('DV',D+'DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('DVB',D+'DejaVuSans-Bold.ttf'))
for b,i,f in [(0,0,'DV'),(1,0,'DVB'),(0,1,'DV'),(1,1,'DVB')]: addMapping('DV',b,i,f)
STAND='8. Dezember 2026'
NAVY=colors.HexColor('#12357a'); GREY=colors.HexColor('#667085'); LINE=colors.HexColor('#c9d1e0'); ALT=colors.HexColor('#f3f6fb')
T=ParagraphStyle('t',fontName='DVB',fontSize=20,leading=25,textColor=NAVY,spaceAfter=3)
S=ParagraphStyle('s',fontName='DV',fontSize=8.5,leading=12,textColor=GREY,spaceAfter=8)
H=ParagraphStyle('h',fontName='DVB',fontSize=13,leading=17,textColor=NAVY,spaceBefore=9,spaceAfter=5)
B=ParagraphStyle('b',fontName='DV',fontSize=9.5,leading=13.5,spaceBefore=3,spaceAfter=3)
C=ParagraphStyle('c',fontName='DV',fontSize=8.5,leading=11.5)
CB=ParagraphStyle('cb',fontName='DVB',fontSize=8.5,leading=11.5,textColor=colors.white)
W=170*mm
def tbl(head,rows,widths):
    data=[[Paragraph(h,CB) for h in head]]+[[Paragraph(c,C) for c in r] for r in rows]
    t=Table(data,colWidths=[w*mm for w in widths],repeatRows=1)
    st=[('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5)]
    for i in range(2,len(data),2): st.append(('BACKGROUND',(0,i),(-1,i),ALT))
    t.setStyle(TableStyle(st)); return t
def foot(c,d):
    c.saveState(); c.setStrokeColor(colors.black); c.setLineWidth(0.6); c.line(20*mm,285*mm,190*mm,285*mm)
    c.setFont('DV',7.5); c.setFillColor(GREY); c.drawString(20*mm,10*mm,'NÖ Ski Alpin · App-Handbuch'); c.drawRightString(190*mm,10*mm,'Seite %d'%d.page); c.restoreState()
P=lambda x:Paragraph(x,B)
e=[Paragraph('NÖ Ski Alpin – App-Handbuch',T),
 Paragraph('Technische Dokumentation für Administrator:innen · Stand '+STAND,S),
 P('<b>Kurz gesagt:</b> Die App ist eine Webseite unter https://noeski-alpin.github.io. Sie läuft in jedem Browser auf Handy, Tablet und PC, ohne Installation aus einem App-Store und ohne Claude-Konto. Der Programmcode liegt bei GitHub, alle Eingaben (Trainings, Notizen, Zugänge, Fotos) liegen in der Datenbank Google Firebase. Rennen, Ergebnisse und Statistik werden stündlich automatisch aktualisiert.'),
 Paragraph('1. Wo liegt was?',H),
 tbl(['Teil','Ort / Adresse','Wofür'],[
  ['App (für alle)','https://noeski-alpin.github.io','Diese Adresse an Trainer:innen und Athlet:innen weitergeben.'],
  ['Programmcode','github.com/noeski-alpin/noeski-alpin.github.io','GitHub-Konto „noeski-alpin“. GitHub Pages veröffentlicht jede Änderung automatisch nach ca. 1 Minute.'],
  ['Datenbank','console.firebase.google.com → Projekt „noeski-alpin“','Firestore-Datenbank (Standort Frankfurt) und anonyme Anmeldung. Zugang über das Google-Konto des Projektinhabers.'],
  ['Automatische Updates','Claude (claude.ai), geplante Aufgabe „stündlich“','Holt Rennen, Ergebnisse, FIS-Punkte und schreibt sie in den Programmcode auf GitHub.'],
  ['Alte Version','claude.ai Artefakt „NÖ Ski Alpin“','Bleibt als Sicherung bestehen; gemeinsame Daten funktionieren dort nur mit Claude-Konto.'],
 ],[32,62,76]),
 Paragraph('2. Dateien im Programmcode (GitHub)',H),
 tbl(['Datei','Inhalt'],[
  ['index.html','Die ganze App: Aussehen, Ansichten, Logik, eingebaute Daten (Kader, Rennkalender skizeit.at, Ergebnisse, Statistik, Analysebericht).'],
  ['oesv.js','Offizieller ÖSV/FIS-Rennkalender Österreich (aus dem PDF eingespielt).'],
  ['demo.js','12 erfundene Test-Trainingseinheiten im Dezember 2026. Kann gelöscht werden, wenn der Test vorbei ist.'],
  ['fb.js','Verbindungsdaten zum Firebase-Projekt (öffentlich unbedenklich, enthält keine Passwörter).'],
  ['photos.js','Platzhalter – Fotos liegen in der Datenbank.'],
  ['logo.png','NÖ-Ski-Logo.'],
  ['favicon.ico, icon-*.png, apple-touch-icon*.png, manifest.json','App-Symbol für Browser-Tab, Homebildschirm und Link-Vorschau (z. B. WhatsApp).'],
  ['docs/Handbuch.pdf','Dieses Dokument. Quelle: docs/handbuch.py.'],
  ['docs/Protokoll.pdf','Protokoll der Änderungen an Verwaltung und Einstellungen. Quelle: docs/protokoll.py.'],
  ['CLAUDE.md','Regeln für Claude, z. B. dass Änderungen an Einstellungen im Protokoll bzw. in diesem Handbuch festgehalten werden.'],
  ['.nojekyll','Technische Hilfsdatei für GitHub Pages (nicht löschen).'],
 ],[48,122]),
 P('<b>Wichtig:</b> Das GitHub-Projekt ist öffentlich (für kostenloses Hosting nötig). Darum stehen dort keine persönlichen Passwörter und keine Fotos – diese liegen nur geschützt in Firebase.'),
 Paragraph('3. Datenbank (Firebase Firestore)',H),
 tbl(['Sammlung / Dokument','Inhalt','Wer schreibt'],[
  ['app/accounts','Alle Zugänge: Admins, Präsident, Trainer:innen (mit Farbe und Gruppen), Athlet:innen (mit Gruppe), gelöschte Athlet:innen, Passwörter.','Admin unter „Zugänge & Codes“; jede:r beim Wählen des eigenen Passworts'],
  ['app/ph-&lt;id&gt;','Profilfoto je Zugang (verkleinertes Bild).','jede:r für sich, Admin für alle'],
  ['calendar','Trainingseinheiten und Ereignisse im Trainingskalender.','Admin, Trainer:innen (eigene)'],
  ['notes','Notizen der Athlet:innen an die Trainer:innen.','Athlet:innen'],
  ['requests','Anforderungen „Analyse aktualisieren“.','Admin'],
 ],[36,92,42]),
 P('Sicherheitsregel: Lesen und Schreiben ist nur aus der App heraus erlaubt (anonyme Firebase-Anmeldung, im Hintergrund). Die Regel steht in Firebase unter Firestore → Regeln: <b>allow read, write: if request.auth != null;</b>'),
 Paragraph('4. Rollen und Anmeldung',H),
 tbl(['Rolle','Sieht / darf'],[
  ['Administrator:in','Alles: Zugänge & Codes, Analysebericht, Dokumente & Einstellungen, alle Trainings bearbeiten, Fotos für alle.'],
  ['Präsident:in','Darf alles ansehen (auch Zugänge sowie Dokumente & Einstellungen), aber nichts eintragen oder ändern.'],
  ['Trainer:in','Nur Kader-Athlet:innen der eigenen Gruppen; Trainings nur in eigenen Gruppen eintragen; eigene Einträge voll, fremde blass und nur lesbar.'],
  ['Athlet:in','Letzte Rennen, Rennkalender, Training (nur eigene Gruppe, mit Notiz an den Trainer), Statistik des eigenen Kaders.'],
 ],[36,134]),
 P('Angemeldet wird mit <b>Nachname und Passwort</b>. Wer ohne Nachnamen eingetragen ist, gibt den Vornamen ein; gibt es mehrere Personen mit demselben Nachnamen, sind Vor- und Nachname nötig. Groß-/Kleinschreibung und Akzente im Namen spielen keine Rolle.'),
 P('Passwörter vergibt und ändert der Admin unter Zugänge & Codes (Spalte „Code“). Hat ein Zugang noch das Standard-Passwort – es steht als Hinweis im Passwortfeld der Anmeldeseite –, verlangt die App nach dem ersten Anmelden ein eigenes Passwort: beliebige Wörter, Zahlen, Groß- und Kleinbuchstaben, höchstens 20 Zeichen, nicht das Standard-Passwort. Die Admin-Zugänge werden dazu nicht aufgefordert; ihr Passwort ändert der Admin selbst unter Zugänge & Codes. Vergessene Passwörter setzt der Admin dort neu.'),
 P('Gelöschte Athlet:innen landen in „Gelöschte Athlet:innen“ und können nicht mehr einloggen. Der Passwort-Schutz ist einfach (die Passwörter liegen lesbar in der Datenbank); für sensible Daten wäre ein Login mit persönlichem Benutzerkonto nötig.'),
 Paragraph('5. Automatische Aktualisierung',H),
 P('Eine geplante Claude-Aufgabe läuft stündlich (Minute 43). Sie prüft skizeit.at, noeski.at, die FIS-Datenbank und ÖSV-Quellen, aktualisiert Rennkalender, Ergebnisse, Athletenstatistik (FIS- und ÖSV-Punkte) und den Analysebericht, und speichert die neue Version auf GitHub. GitHub Pages veröffentlicht sie automatisch. Die Aufgabe ist auf claude.ai unter „Geplante Aufgaben“ zu sehen. Was jeder Lauf geändert hat, zeigt der Info-Button „i“ in der App; Änderungen an der Aufgabe selbst (Zeitplan, Auftragstext, Modell) stehen im Protokoll (docs/Protokoll.pdf).'),
 P('Hinweis: Der Button „Analyse anfordern“ speichert die Anforderung in Firebase; Claude kann Firebase nicht lesen. Der Bericht kommt daher nach Zeitplan; für sofort einfach im Claude-Chat Bescheid geben.'),
 Paragraph('6. App am Handy installieren',H),
 tbl(['Gerät','Schritte'],[
  ['iPhone / iPad (Safari)','1. https://noeski-alpin.github.io in Safari öffnen · 2. Teilen-Symbol (Quadrat mit Pfeil) · 3. „Zum Home-Bildschirm“ · 4. „Hinzufügen“.'],
  ['Android (Chrome)','1. Adresse in Chrome öffnen · 2. Menü ⋮ oben rechts · 3. „Zum Startbildschirm hinzufügen“ bzw. „App installieren“ · 4. Bestätigen.'],
  ['PC / Mac','Adresse im Browser öffnen und als Lesezeichen speichern; in Chrome/Edge geht auch „App installieren“ in der Adresszeile.'],
 ],[36,134]),
 P('Danach erscheint das NÖ-Ski-Symbol am Startbildschirm und öffnet die App wie eine normale App. Updates kommen automatisch – nichts neu installieren.'),
 Paragraph('7. Laufende Verwaltung',H),
 P('• <b>Neue Athlet:innen / Trainer:innen:</b> Admin → Zugänge & Codes → hinzufügen, Gruppe wählen, Passwort vergeben (oder Standard-Passwort für den ersten Login), Speichern.'),
 P('• <b>Fotos:</b> Jede:r kann im Kopfbereich das eigene Foto hochladen oder aufnehmen; der Admin für alle unter Zugänge & Codes.'),
 P('• <b>Testeinheiten entfernen:</b> Claude bitten, demo.js zu leeren.'),
 P('• <b>Änderungen an der App:</b> Im Claude-Chat beschreiben; Claude ändert den Code auf GitHub, nach ca. 1 Minute ist die neue Version online. Änderungen an Einstellungen trägt Claude im Protokoll ein und passt bei Bedarf dieses Handbuch an.'),
 P('• <b>Datensicherung:</b> Firebase → Firestore → Daten zeigt alle Einträge; GitHub speichert jede Version des Codes (Reiter „Commits“).'),
 Paragraph('8. Eigentum übertragen',H),
 P('• <b>Firebase:</b> Zahnrad → Nutzer und Berechtigungen → Mitglied hinzufügen → Rolle „Inhaber“. Neue Person bestätigt per E-Mail; danach kann das alte Konto entfernt werden.'),
 P('• <b>GitHub:</b> Repository → Settings → General → ganz unten „Transfer ownership“ an ein anderes GitHub-Konto oder eine Organisation (z. B. des Verbands). Die Adresse ändert sich dann auf den neuen Kontonamen.'),
 P('• <b>Empfehlung:</b> immer mindestens zwei Inhaber:innen eintragen.'),
 Paragraph('9. Kosten und Grenzen',H),
 P('GitHub Pages und der Firebase-Tarif „Spark“ sind kostenlos und brauchen keine Zahlungsdaten. Firebase erlaubt täglich 50.000 Lese- und 20.000 Schreibvorgänge sowie 1 GiB Speicher – für den Kaderbetrieb weit ausreichend.'),
 Paragraph('10. Datenschutz',H),
 P('In Firebase liegen Namen, Fotos und Notizen, auch von Minderjährigen (Serverstandort Frankfurt, EU). Der Verband sollte die App in seiner Datenschutzinformation erwähnen und bei Minderjährigen die Zustimmung der Eltern einholen. Ergebnisse und Kaderlisten stammen aus öffentlichen Quellen (noeski.at, skizeit.at, FIS).'),
]
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=17*mm,bottomMargin=16*mm,title='NÖ Ski Alpin – App-Handbuch',author='LSV NÖ Ski Alpin')
doc.build(e,onFirstPage=foot,onLaterPages=foot)
