"""Build the German and Polish timesheet templates (xlsx + pdf) and their landing pages.

Run from the site root with a Python that has openpyxl and reportlab:
    python scripts/build_local_templates.py
Edit texts in LANGS below. Pages are written to LANGS[*]["page"], files to templates/files/.
"""
import html
import json
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.page import PageMargins
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

SITE = "https://www.gocharlieapp.com"
GREEN = "11244B"
FONT_DIR = "/System/Library/Fonts/Supplemental"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FONT_DIR, "Arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "Arial Bold.ttf")))

LANGS = {
    "de": {
        "file": "stundenzettel-vorlage",
        "page": "de/vorlagen/stundenzettel-vorlage/",
        "html_lang": "de-DE",
        "sheet": "Stundenzettel",
        "title_doc": "Stundenzettel (Woche)",
        "fields": ["Name", "Firma", "Woche vom", "Stundensatz (€)"],
        "cols": ["Datum", "Kunde / Auftrag", "Einsatzort (Adresse)", "Beginn", "Ende", "Pause (Min.)", "Stunden", "Betrag (€)", "Bemerkung"],
        "total": "Summe",
        "sign": "Unterschrift Auftraggeber: ____________________",
        "date": "Datum: ____________",
        "money_fmt": '#,##0.00 "€"',
        "footer": "Kostenlose Vorlage von Go Charlie (gocharlieapp.com). Die kostenlose App Go Charlie füllt Stunden und Rechnungen für dich aus.",
        "store_cc": "de",
        "play_hl": "de",
        "apple_badge": "de-de",
        "play_badge": "de",
        "meta_title": "Stundenzettel Vorlage kostenlos (Excel & PDF) für Dienstleister | Go Charlie",
        "meta_desc": "Kostenlose Stundenzettel-Vorlage für Selbstständige und Dienstleister: Excel rechnet Stunden und Betrag aus, PDF zum Ausdrucken. Ohne Anmeldung.",
        "h1": "Stundenzettel Vorlage kostenlos – Excel & PDF",
        "updated": "Aktualisiert: 2026-12-18 • Lesezeit: ~4 Min.",
        "nav": [("/de/gps-time-tracking/", "GPS‑Zeiterfassung"), ("/de/tools/", "Kostenlose Tools"), ("/de/guides/", "Alle Leitfäden")],
        "footer_html": '© 2026 Go Charlie • <a href="/de/">Start</a> • <a href="/de/guides/">Leitfäden</a> • <a href="/de/privacy/">Datenschutz</a> • Kontakt: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
        "dl_xlsx": "⬇ Excel herunterladen (.xlsx)",
        "dl_pdf": "⬇ PDF zum Ausdrucken",
        "cta": "Jetzt mit Go Charlie starten",
        "body": """
    <p>
      Ein kostenloser Stundenzettel für eine Woche – für Dienstleister, Hausmeisterservice, Reinigung, Garten- und Landschaftsbau und alle Selbstständigen, die nach Stunden abrechnen. Die Excel-Datei rechnet Stunden und Betrag selbst aus, das PDF kannst du ausdrucken und auf der Baustelle ausfüllen.
    </p>
    {downloads}
    <h2>Was steht im Stundenzettel?</h2>
    <ul>
      <li>Datum, Kunde oder Auftrag und Einsatzort für jeden Termin.</li>
      <li>Beginn, Ende, Pause in Minuten und die geleisteten Stunden (in Excel automatisch berechnet).</li>
      <li>Einmal oben dein Stundensatz, dazu der Betrag pro Zeile und für die Woche.</li>
      <li>Eine Zeile für die Unterschrift des Auftraggebers.</li>
    </ul>
    <h2>So füllst du ihn aus</h2>
    <ol>
      <li>Name, Firma und Stundensatz einmal eintragen.</li>
      <li>Nach jedem Einsatz Datum, Auftrag und Adresse notieren.</li>
      <li>Beginn, Ende und Pause eintragen. Excel rechnet die Stunden aus; auf Papier auf die Viertelstunde runden.</li>
      <li>Am Ende der Woche die Summen für die Rechnung verwenden.</li>
    </ol>
    <h2>Unterschrift vom Kunden</h2>
    <p>
      Bei Arbeiten auf Stundenbasis wollen viele Auftraggeber die Stunden gegenzeichnen – bei Bauleistungen nach VOB/B sind Stundenlohnzettel sogar üblich und regelmäßig vorzulegen. Lass den Stundenzettel deshalb am Ende des Einsatzes oder der Woche unterschreiben. Das erspart Diskussionen bei der Rechnung.
    </p>
    <h2>Tipps, damit keine Stunde verloren geht</h2>
    <ul>
      <li>Direkt vor Ort ausfüllen, nicht am Freitag: kurze Einsätze vergisst man zuerst.</li>
      <li>Fahrten zum Baumarkt oder Großhandel als eigene Zeile notieren.</li>
      <li>Die Adresse in jeder Zeile hilft, wenn der Kunde fragt: „Wie lange waren Sie hier?“</li>
      <li>Jede Woche eine Kopie für die Buchhaltung aufheben.</li>
    </ul>
    <h2>Oder lass das Handy den Stundenzettel ausfüllen</h2>
    <p>
      Wenn dir ein Stundenzettel auf Papier oder in Excel zu viel Arbeit ist: Go Charlie ist eine App, die ihn für dich ausfüllt. Du speicherst die Adresse eines Auftrags einmal, und die Zeit vor Ort wird erfasst, wenn du ankommst und wieder gehst.
    </p>
    <ol>
      <li><strong>Jede Adresse einmal speichern.</strong></li>
      <li><strong>Morgens auf „Arbeit starten“ tippen.</strong></li>
      <li><strong>Arbeiten.</strong> Die Zeit läuft, wenn du ankommst, und stoppt, wenn du gehst. Pausen mit einem Tipp.</li>
      <li><strong>Abends im Kalender prüfen</strong> und jeden Eintrag bei Bedarf von Hand ändern.</li>
    </ol>
    <p>
      Der Standort wird nur genutzt, um die Zeit an deinen gespeicherten Orten zu starten und zu stoppen. Fahrten zwischen den Aufträgen werden nicht erfasst, und die Daten werden nie verkauft. Die App funktioniert auch ohne Netz und synchronisiert später.
    </p>
    <ul>
      <li>Belege fotografieren: der <a href="/de/receipt-scanner/">Belegscanner</a> liest die Positionen mit KI und ordnet das Material dem Auftrag zu.</li>
      <li>Rechnungen als PDF aus erfassten Stunden und Material – oder online mit dem kostenlosen <a href="/de/tools/invoice-generator/">Rechnungsgenerator</a>.</li>
      <li>Stundennachweise und <a href="/de/reports/">Berichte</a> als PDF, CSV oder Excel.</li>
    </ul>
    <h2>Häufige Fragen</h2>
    <h3>Ist die Stundenzettel-Vorlage kostenlos?</h3>
    <p>Ja. Excel- oder PDF-Datei herunterladen, ohne Anmeldung und ohne E-Mail-Adresse.</p>
    <h3>Rechnet die Excel-Vorlage die Stunden aus?</h3>
    <p>Ja. Beginn, Ende und Pause eintragen, und sie berechnet die Stunden, den Betrag zu deinem Stundensatz und die Wochensummen. Auch Schichten über Mitternacht werden richtig gerechnet.</p>
    <h3>Funktioniert sie mit LibreOffice oder Google Tabellen?</h3>
    <p>Ja, die Datei ist ein normales .xlsx und lässt sich in LibreOffice Calc und Google Tabellen öffnen.</p>
    <h3>Kann ich die Stunden auch online ausrechnen?</h3>
    <p>Ja, mit dem kostenlosen <a href="/de/tools/time-card-calculator/">Arbeitszeitrechner</a> – mit Pausen, Nachtschichten und PDF.</p>
    <p>
      Weitere kostenlose Tools: <a href="/de/tools/invoice-generator/">Rechnungsgenerator</a> • <a href="/de/tools/estimate-generator/">Angebotsgenerator</a> • <a href="/de/tools/time-card-calculator/">Arbeitszeitrechner</a>
    </p>
""",
        "faq": [
            ("Ist die Stundenzettel-Vorlage kostenlos?", "Ja. Excel- oder PDF-Datei herunterladen, ohne Anmeldung und ohne E-Mail-Adresse."),
            ("Rechnet die Excel-Vorlage die Stunden aus?", "Ja. Beginn, Ende und Pause eintragen, und sie berechnet die Stunden, den Betrag zu deinem Stundensatz und die Wochensummen."),
            ("Funktioniert sie mit LibreOffice oder Google Tabellen?", "Ja, die Datei ist ein normales .xlsx und lässt sich in LibreOffice Calc und Google Tabellen öffnen."),
        ],
    },
    "pl": {
        "file": "ewidencja-godzin-pracy-wzor",
        "page": "pl/szablony/ewidencja-godzin-pracy-wzor/",
        "html_lang": "pl-PL",
        "sheet": "Ewidencja godzin",
        "title_doc": "Ewidencja godzin pracy (tydzień)",
        "fields": ["Imię i nazwisko", "Firma", "Tydzień od", "Stawka godzinowa (zł)"],
        "cols": ["Data", "Klient / zlecenie", "Miejsce pracy (adres)", "Od", "Do", "Przerwa (min)", "Godziny", "Kwota (zł)", "Uwagi"],
        "total": "Razem",
        "sign": "Podpis zleceniodawcy: ____________________",
        "date": "Data: ____________",
        "money_fmt": '#,##0.00 "zł"',
        "footer": "Darmowy szablon od Go Charlie (gocharlieapp.com). Darmowa aplikacja Go Charlie sama uzupełnia godziny i faktury.",
        "store_cc": "pl",
        "play_hl": "pl",
        "apple_badge": "pl-pl",
        "play_badge": "pl",
        "meta_title": "Ewidencja godzin pracy – darmowy wzór Excel i PDF | Go Charlie",
        "meta_desc": "Darmowy wzór ewidencji godzin pracy (zestawienie godzin) dla jednoosobowych firm i freelancerów: Excel sam liczy godziny i kwotę, PDF do druku. Bez rejestracji.",
        "h1": "Ewidencja godzin pracy – darmowy wzór w Excelu i PDF",
        "updated": "Aktualizacja: 2026-12-18 • Czas czytania: ~4 min",
        "nav": [("/pl/gps-time-tracking/", "GPS"), ("/pl/tools/", "Darmowe narzędzia"), ("/pl/guides/", "Wszystkie poradniki")],
        "footer_html": '© 2026 Go Charlie • <a href="/pl/">Start</a> • <a href="/pl/guides/">Poradniki</a> • <a href="/pl/privacy/">Prywatność</a> • Kontakt: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
        "dl_xlsx": "⬇ Pobierz Excel (.xlsx)",
        "dl_pdf": "⬇ Pobierz PDF do druku",
        "cta": "Zacznij z Go Charlie już dziś",
        "body": """
    <p>
      Darmowy tygodniowy wzór ewidencji godzin pracy (zestawienia godzin) dla złotych rączek, firm sprzątających, ogrodników i wszystkich, którzy rozliczają się za godzinę. Plik Excel sam liczy godziny i kwotę, a PDF możesz wydrukować i wypełniać na budowie.
    </p>
    {downloads}
    <h2>Co zawiera wzór?</h2>
    <ul>
      <li>Datę, klienta lub zlecenie i adres każdej wizyty.</li>
      <li>Godzinę rozpoczęcia i zakończenia, przerwę w minutach i przepracowane godziny (w Excelu liczone automatycznie).</li>
      <li>Stawkę godzinową wpisaną raz na górze oraz kwotę za każdy wiersz i cały tydzień.</li>
      <li>Miejsce na podpis zleceniodawcy.</li>
    </ul>
    <h2>Jak wypełnić zestawienie godzin</h2>
    <ol>
      <li>Wpisz raz imię i nazwisko, firmę i stawkę godzinową.</li>
      <li>Po każdej wizycie zapisz datę, zlecenie i adres.</li>
      <li>Dodaj godzinę rozpoczęcia, zakończenia i przerwę. Excel policzy godziny; na papierze zaokrąglaj do kwadransa.</li>
      <li>Na koniec tygodnia użyj sum do faktury lub rachunku.</li>
    </ol>
    <h2>Umowa zlecenie i rozliczenie godzinowe</h2>
    <p>
      Przy umowie zlecenia strony muszą ustalić, jak potwierdzana jest liczba godzin wykonania zlecenia – ze względu na minimalną stawkę godzinową. Podpisane przez obie strony tygodniowe zestawienie godzin to prosty sposób, żeby mieć to na piśmie. Przy współpracy B2B takie zestawienie ułatwia z kolei rozliczenie faktury z klientem.
    </p>
    <h2>Wskazówki, żeby nie tracić godzin</h2>
    <ul>
      <li>Wypełniaj na miejscu, nie w piątek: krótkie wizyty zapomina się najszybciej.</li>
      <li>Wyjazdy po materiał do hurtowni zapisuj jako osobny wiersz.</li>
      <li>Adres w każdym wierszu pomaga, gdy klient pyta: „Ile Pan tu był?”.</li>
      <li>Zachowuj kopię każdego tygodnia do rozliczeń.</li>
    </ul>
    <h2>Albo niech telefon wypełni ewidencję za Ciebie</h2>
    <p>
      Jeśli papierowa lub excelowa ewidencja to dla Ciebie kolejna robota, Go Charlie to aplikacja, która robi to sama. Zapisujesz adres zlecenia raz, a czas na miejscu zapisuje się, gdy przyjeżdżasz i gdy wyjeżdżasz.
    </p>
    <ol>
      <li><strong>Zapisz każdy adres raz.</strong></li>
      <li><strong>Rano dotknij „Rozpocznij pracę”.</strong></li>
      <li><strong>Pracuj.</strong> Czas rusza, gdy przyjedziesz, i zatrzymuje się, gdy odjedziesz. Przerwa jednym dotknięciem.</li>
      <li><strong>Wieczorem sprawdź kalendarz</strong> i w razie potrzeby popraw wpis ręcznie.</li>
    </ol>
    <p>
      Lokalizacja służy tylko do startu i zatrzymania czasu w zapisanych miejscach. Dojazdy między zleceniami nie są liczone, a dane nigdy nie są sprzedawane. Aplikacja działa bez zasięgu i synchronizuje się później.
    </p>
    <ul>
      <li>Zrób zdjęcie paragonu: <a href="/pl/receipt-scanner/">skaner paragonów</a> odczyta pozycje z pomocą AI i przypisze materiał do zlecenia.</li>
      <li>Faktury PDF z zapisanych godzin i materiałów – albo online w darmowym <a href="/pl/tools/invoice-generator/">generatorze faktur</a>.</li>
      <li>Zestawienia godzin i <a href="/pl/reports/">raporty</a> w PDF, CSV lub Excelu.</li>
    </ul>
    <h2>Najczęstsze pytania</h2>
    <h3>Czy wzór ewidencji godzin jest darmowy?</h3>
    <p>Tak. Pobierz plik Excel lub PDF, bez rejestracji i bez podawania e-maila.</p>
    <h3>Czy wersja Excel sama liczy godziny?</h3>
    <p>Tak. Wpisz godzinę rozpoczęcia, zakończenia i przerwę, a policzy godziny, kwotę według Twojej stawki i sumy tygodniowe. Zmiany przez północ też liczą się poprawnie.</p>
    <h3>Czy działa w LibreOffice i Arkuszach Google?</h3>
    <p>Tak, to zwykły plik .xlsx, który otworzysz w LibreOffice Calc i w Arkuszach Google.</p>
    <h3>Czy mogę policzyć godziny online?</h3>
    <p>Tak, w darmowym <a href="/pl/tools/time-card-calculator/">kalkulatorze godzin pracy</a> – z przerwami, nocnymi zmianami i PDF.</p>
    <p>
      Więcej darmowych narzędzi: <a href="/pl/tools/invoice-generator/">generator faktur</a> • <a href="/pl/tools/estimate-generator/">generator wycen</a> • <a href="/pl/tools/time-card-calculator/">kalkulator godzin pracy</a>
    </p>
""",
        "faq": [
            ("Czy wzór ewidencji godzin jest darmowy?", "Tak. Pobierz plik Excel lub PDF, bez rejestracji i bez podawania e-maila."),
            ("Czy wersja Excel sama liczy godziny?", "Tak. Wpisz godzinę rozpoczęcia, zakończenia i przerwę, a policzy godziny, kwotę według Twojej stawki i sumy tygodniowe."),
            ("Czy działa w LibreOffice i Arkuszach Google?", "Tak, to zwykły plik .xlsx, który otworzysz w LibreOffice Calc i w Arkuszach Google."),
        ],
    },
}

ROWS = range(9, 30)  # 21 lines, as in the English template
WIDTHS = {"A": 12, "B": 24, "C": 28, "D": 10, "E": 10, "F": 12, "G": 9, "H": 13, "I": 24}


def build_xlsx(t, path):
    wb = Workbook()
    ws = wb.active
    ws.title = t["sheet"]
    for col, w in WIDTHS.items():
        ws.column_dimensions[col].width = w
    ws["A1"] = t["title_doc"]
    ws["A1"].font = Font(bold=True, size=16, color=GREEN)
    for i, label in enumerate(t["fields"]):
        c = ws.cell(row=3 + i, column=1, value=label)
        c.font = Font(bold=True)
        ws.merge_cells(start_row=3 + i, start_column=2, end_row=3 + i, end_column=3)
    ws.column_dimensions["A"].width = 22
    ws["B5"].number_format = "DD.MM.YYYY"
    ws["B6"] = 0
    ws["B6"].number_format = t["money_fmt"]
    thin = Side(style="thin", color="D7D7D7")
    for j, name in enumerate(t["cols"]):
        c = ws.cell(row=8, column=1 + j, value=name)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=GREEN)
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in ROWS:
        ws[f"A{r}"].number_format = "DD.MM.YYYY"
        ws[f"D{r}"].number_format = "HH:MM"
        ws[f"E{r}"].number_format = "HH:MM"
        ws[f"G{r}"] = f'=IF(AND(D{r}<>"",E{r}<>""),ROUND(MOD(E{r}-D{r},1)*24-N(F{r})/60,2),"")'
        ws[f"G{r}"].number_format = "0.00"
        ws[f"H{r}"] = f'=IF(G{r}="","",G{r}*$B$6)'
        ws[f"H{r}"].number_format = t["money_fmt"]
        for col in "ABCDEFGHI":
            ws[f"{col}{r}"].border = Border(bottom=thin)
    ws["F31"] = t["total"]
    ws["F31"].font = Font(bold=True)
    ws["G31"] = "=SUM(G9:G29)"
    ws["G31"].number_format = "0.00"
    ws["G31"].font = Font(bold=True)
    ws["H31"] = "=SUM(H9:H29)"
    ws["H31"].number_format = t["money_fmt"]
    ws["H31"].font = Font(bold=True)
    ws["A34"] = t["sign"]
    ws["E34"] = t["date"]
    ws["A36"] = t["footer"]
    ws["A36"].font = Font(italic=True, color="6B7280")
    ws.freeze_panes = "A9"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.4, right=0.4, top=0.5, bottom=0.5)
    wb.save(path)


def build_pdf(t, lang, path):
    W, H = landscape(A4)
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(t["title_doc"])
    c.setAuthor("Go Charlie")
    m = 36
    y = H - m - 6
    c.setFillColor(colors.HexColor("#" + GREEN))
    c.setFont("Arial-Bold", 18)
    c.drawString(m, y, t["title_doc"])
    c.setFillColor(colors.black)
    c.setFont("Arial", 10)
    y -= 26
    for i, label in enumerate(t["fields"]):
        x = m + (i % 2) * 380
        yy = y - (i // 2) * 20
        c.setFont("Arial-Bold", 10)
        c.drawString(x, yy, label + ":")
        c.setStrokeColor(colors.HexColor("#9CA3AF"))
        c.line(x + 130, yy - 2, x + 340, yy - 2)
    y -= 56
    widths = [62, 125, 160, 48, 48, 62, 52, 70, 143]
    scale = (W - 2 * m) / sum(widths)
    widths = [w * scale for w in widths]
    row_h = 19
    c.setFillColor(colors.HexColor("#" + GREEN))
    c.rect(m, y - 6, W - 2 * m, 22, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Arial-Bold", 8.5)
    x = m
    for w, name in zip(widths, t["cols"]):
        c.drawString(x + 4, y + 2, name)
        x += w
    c.setFillColor(colors.black)
    c.setStrokeColor(colors.HexColor("#D7D7D7"))
    y -= 6
    for _ in range(14):
        y -= row_h
        c.line(m, y, W - m, y)
        x = m
        for w in widths[:-1]:
            x += w
            c.line(x, y, x, y + row_h)
    y -= 22
    c.setFont("Arial-Bold", 10)
    tx = m + sum(widths[:6])
    c.drawRightString(tx - 6, y, t["total"] + ":")
    c.line(tx, y - 3, tx + widths[6] + widths[7], y - 3)
    y -= 34
    c.setFont("Arial", 10)
    c.drawString(m, y, t["sign"])
    c.drawString(m + 420, y, t["date"])
    c.setFont("Arial", 8)
    c.setFillColor(colors.HexColor("#6B7280"))
    url = f"{SITE}/{lang}/?utm_source=template&utm_medium=pdf&utm_campaign={t['file']}"
    c.drawString(m, m - 8, t["footer"])
    c.linkURL(url, (m, m - 12, m + 520, m + 2), relative=0)
    c.showPage()
    c.save()


def build_page(t, lang):
    page_url = f"{SITE}/{t['page']}"
    files = f"/templates/files/{t['file']}"
    downloads = (
        '<div class="callout" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;">\n'
        f'      <a href="{files}.xlsx" download>{t["dl_xlsx"]}</a>\n'
        f'      <a href="{files}.pdf" download>{t["dl_pdf"]}</a>\n'
        "    </div>"
    )
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in t["faq"]
        ],
    }
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": t["h1"],
        "inLanguage": t["html_lang"],
        "datePublished": "2026-12-18",
        "dateModified": "2026-12-18",
        "author": {"@type": "Organization", "name": "Go Charlie", "url": SITE + "/"},
        "publisher": {"@type": "Organization", "name": "Go Charlie", "url": SITE + "/",
                      "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}},
        "mainEntityOfPage": {"@type": "WebPage", "@id": page_url},
    }
    en = f"{SITE}/templates/timesheet-template-for-contractors/"
    alts = [(en, "en"), (f"{SITE}/{LANGS['de']['page']}", "de"), (f"{SITE}/{LANGS['pl']['page']}", "pl"), (en, "x-default")]
    alt_html = "\n".join(f'  <link rel="alternate" href="{h}" hreflang="{l}" />' for h, l in alts)
    nav = "\n".join(f'        <a href="{h}">{html.escape(n)}</a>' for h, n in t["nav"])
    title = html.escape(t["meta_title"])
    desc = html.escape(t["meta_desc"])
    style = open(os.path.join(os.path.dirname(__file__), "..", "templates/timesheet-template-for-contractors/index.html"), encoding="utf-8").read()
    style = style[style.index("  <style>"): style.index("</head>")]
    apple = f"https://apps.apple.com/{t['store_cc']}/app/id6757809629"
    play = f"https://play.google.com/store/apps/details?id=com.tomakles.baxilancer&hl={t['play_hl']}"
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script src="/assets/lang.js" defer></script>
  <link rel="stylesheet" href="/assets/footer.css" />
  <script src="/assets/footer.js?v=ga4" defer></script>

  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1" />
  <link rel="canonical" href="{page_url}" />

{alt_html}

  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <meta name="theme-color" content="#11244b" />

  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Go Charlie" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:image" content="{SITE}/logo.png" />
  <meta name="twitter:card" content="summary_large_image" />

  <script type="application/ld+json">
{json.dumps(article, ensure_ascii=False, indent=2)}
  </script>
  <script type="application/ld+json">
{json.dumps(faq, ensure_ascii=False, indent=2)}
  </script>
{style}</head>
<body>
<header>
  <div class="header-inner">
    <div class="top">
      <a class="brand" href="/{lang}/">
        <img src="/favicon-192x192.png" alt="Go Charlie logo" class="logo-icon" width="72" height="72">
        <div class="logo-text"><span>GO</span> CHARLIE</div>
      </a>
      <div class="nav">
{nav}
      </div>
    </div>
    <div class="title">
      <h1>{html.escape(t['h1'])}</h1>
      <div class="meta">{t['updated']}</div>
    </div>
  </div>
</header>
<main>
  <article>
{t['body'].replace('{downloads}', downloads)}
    <div class="callout" style="display: flex; flex-direction: column; align-items: center; gap: 16px;">
      <p style="margin: 0; font-weight: bold;">{t['cta']}</p>
      <div style="display: flex; gap: 16px; justify-content: center; align-items: center; flex-wrap: wrap;">
        <a href="{apple}" target="_blank" rel="noopener noreferrer">
          <img src="https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/{t['apple_badge']}?size=250x83&amp;releaseDate=1711929600" alt="App Store" style="height: 44px; border-radius: 6px; transform: translateY(2px);">
        </a>
        <a href="{play}" target="_blank" style="display: flex; align-items: center;" title="Google Play">
          <img src="https://play.google.com/intl/en_us/badges/static/images/badges/{t['play_badge']}_badge_web_generic.png" alt="Google Play" style="height: 64px;">
        </a>
      </div>
    </div>
  </article>
</main>
<footer>
  {t['footer_html']}
</footer>
</body>
</html>
"""


def main():
    root = os.path.join(os.path.dirname(__file__), "..")
    for lang, t in LANGS.items():
        base = os.path.join(root, "templates/files", t["file"])
        build_xlsx(t, base + ".xlsx")
        build_pdf(t, lang, base + ".pdf")
        out = os.path.join(root, t["page"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(build_page(t, lang))
        print("built", lang, t["page"])


if __name__ == "__main__":
    main()
