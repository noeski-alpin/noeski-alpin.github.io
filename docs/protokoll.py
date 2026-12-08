import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
NAVY=colors.HexColor('#12357a'); GREY=colors.HexColor('#667085'); LINE=colors.HexColor('#c9d1e0'); ALT=colors.HexColor('#f3f6fb')
T=ParagraphStyle('t',fontName='DVB',fontSize=20,leading=25,textColor=NAVY,spaceAfter=3)
S=ParagraphStyle('s',fontName='DV',fontSize=8.5,leading=12,textColor=GREY,spaceAfter=8)
H=ParagraphStyle('h',fontName='DVB',fontSize=13,leading=17,textColor=NAVY,spaceBefore=12,spaceAfter=6)
B=ParagraphStyle('b',fontName='DV',fontSize=9.5,leading=13.5)
C=ParagraphStyle('c',fontName='DV',fontSize=8.5,leading=11.5)
CB=ParagraphStyle('cb',fontName='DVB',fontSize=8.5,leading=11.5,textColor=colors.white)
def tbl(head,rows,widths):
    data=[[Paragraph(h,CB) for h in head]]+[[Paragraph(c,C) for c in r] for r in rows]
    t=Table(data,colWidths=widths,repeatRows=1)
    st=[('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5)]
    for i in range(2,len(data),2): st.append(('BACKGROUND',(0,i),(-1,i),ALT))
    t.setStyle(TableStyle(st)); return t
def foot(c,d):
    c.saveState(); c.setStrokeColor(colors.black); c.setLineWidth(0.6); c.line(20*mm,285*mm,190*mm,285*mm)
    c.setFont('DV',7.5); c.setFillColor(GREY); c.drawString(20*mm,10*mm,'NÖ Ski Alpin · Protokoll'); c.drawRightString(190*mm,10*mm,'Seite %d'%d.page); c.restoreState()
W=170*mm
e=[Paragraph('NÖ Ski Alpin – Protokoll',T),
   Paragraph('Änderungen an Verwaltung und automatischer Aktualisierung · Stand 8. Dezember 2026, 15:55 Uhr',S),
   Paragraph('Dieses Protokoll hält fest, was an der Einrichtung der App geändert wurde (Aufgaben, Zugriffe, Modell). Die stündlichen Daten-Aktualisierungen stehen in der App unter dem Info-Button „i“. Neueste Einträge stehen oben.',B),
   Paragraph('8. Dezember 2026 – Stündliche Aufgabe neu angelegt',H),
   Paragraph('Auftrag (Thomas): Das Repository noeski-alpin/noeski-alpin.github.io mit Schreibzugriff einbinden, die geplante Aufgabe „NÖ Ski Alpin: Analyse & App-Aktualisierung (stündlich)“ dort mit demselben Auftragstext und Zeitplan neu anlegen und die alte Aufgabe erst löschen, wenn die neue läuft – ohne Lücke und ohne doppelte Läufe.',B),
   Spacer(1,6),
   tbl(['Uhrzeit','Schritt','Ergebnis'],[
     ['14:50','Repository mit Schreibzugriff (push) eingebunden und geklont','Erledigt. Test-Push (Trockenlauf) wurde angenommen.'],
     ['14:51','Neue Aufgabe angelegt: gleicher Name, wortgleicher Auftragstext, stündlich zur Minute 43','Erledigt. Erster Lauf um 15:43 Uhr. Läufe werden automatisch genehmigt, Benachrichtigungen aus (wie bisher).'],
     ['14:51','Alte Aufgabe pausiert (nicht gelöscht)','Erledigt. Ihr letzter Lauf war um 14:43 Uhr; so laufen um 15:43 Uhr nicht zwei Aufgaben gleichzeitig.'],
     ['14:52','Modell der neuen Aufgabe auf Claude Opus 5.5 umgestellt','Erledigt. Beim Anlegen war Claude Fable 5.2 voreingestellt; jetzt wie bei der alten Aufgabe.'],
     ['14:53','Dieses Protokoll in die Dokumente der App aufgenommen','Erledigt (docs/Protokoll.pdf, Verweis unter „Dokumente & Einstellungen“).'],
     ['14:55','Regel festgelegt: Künftige Änderungen an Protokoll oder Einstellungen werden im Protokoll bzw. in der Anleitung (Handbuch) festgehalten','Erledigt. Die Regel steht in CLAUDE.md im Programmcode und gilt für jede Claude-Sitzung in diesem Repository; die Quelle des Protokolls liegt unter docs/protokoll.py.'],
     ['15:00','Logo für Browser-Tab und Link-Vorschau (z. B. WhatsApp) ergänzt: Seitenkopf von index.html bereinigt (bisher doppelter Dokumentkopf), Vorschau-Angaben mit NÖ-Ski-Logo und neue Datei favicon.ico','Erledigt. Aussehen der App unverändert (Vergleich alt/neu im Browser). WhatsApp zeigt die Vorschau bei bereits geteilten Links eventuell erst verzögert.'],
     ['15:40','Handbuch (Anleitung) angepasst: Anmeldung mit Nachname und Passwort statt „Name + 4-stelliger Code“, Standard-Passwort und eigenes Passwort beim ersten Anmelden, Rolle Präsident:in, neue Dateien (Protokoll, Symbole, CLAUDE.md)','Erledigt. Das Handbuch wurde im gleichen Stil neu aufgebaut; die Quelle liegt jetzt unter docs/handbuch.py. An der Anmeldung selbst wurde nichts geändert.'],
     ['15:53','Erster Lauf der neuen Aufgabe geprüft, alte Aufgabe gelöscht','Erledigt. Der Lauf um 15:43 Uhr war erfolgreich und hat um 15:49 Uhr den neuen Stand auf GitHub veröffentlicht (nur index.html geändert). Danach wurde die alte, pausierte Aufgabe gelöscht. Es ist kein Lauf ausgefallen und keiner doppelt gelaufen.'],
   ],[16*mm,72*mm,82*mm]),
   Paragraph('Stand der Aufgaben',H),
   tbl(['Aufgabe','Zeitplan','Modell','Status'],[
     ['NÖ Ski Alpin: Analyse & App-Aktualisierung (stündlich) – neu, angelegt 8.12.2026','stündlich, Minute 43','Claude Opus 5.5','aktiv, erster Lauf 15:43 Uhr erfolgreich'],
     ['NÖ Ski Alpin: Analyse & App-Aktualisierung (stündlich) – alt, angelegt 5.12.2026','–','–','gelöscht am 8.12.2026, 15:53 Uhr'],
   ],[78*mm,30*mm,26*mm,36*mm]),
   Spacer(1,8),
   Paragraph('Unverändert geblieben: Auftragstext und Umfang der Aufgabe (Ergebnisse, neue Rennen, Veränderungen und Absagen, Athletenstatistik), der Programmcode der App außer dem Verweis auf dieses Protokoll und dem Seitenkopf (Logo), die Datenbank (Firebase) und alle Zugänge.',B),
]
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=18*mm,bottomMargin=18*mm,title='NÖ Ski Alpin – Protokoll',author='LSV NÖ Ski Alpin')
doc.build(e,onFirstPage=foot,onLaterPages=foot)
