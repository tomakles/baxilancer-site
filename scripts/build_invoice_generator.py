#!/usr/bin/env python3
"""Builds the free invoice generator page in every site language.

Run from the site root:  python3 scripts/build_invoice_generator.py
Writes /tools/invoice-generator/ (en) and /<lang>/tools/invoice-generator/.
Edit the texts here, not in the generated pages.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.baxilancer.ovh"
DATE = "2026-12-09"
CSS = open(os.path.join(ROOT, "scripts", "invoice-generator.head.css.html")).read()
CURRENCIES = ["USD", "EUR", "GBP", "CAD", "AUD", "CZK", "PLN", "CHF"]


def path(lang):
    return "/tools/invoice-generator/" if lang == "en" else f"/{lang}/tools/invoice-generator/"


def home(lang):
    return "/" if lang == "en" else f"/{lang}/"


T = {
    "en": dict(
        html_lang="en-US", locale="en-US", cur="USD", paper="letter", datefmt="m/d/y",
        title="Free Invoice Generator for Contractors: Make a PDF Invoice Online | BAXILANCER",
        desc="Free online invoice generator for contractors and tradespeople. Fill in labor, materials and sales tax and download a PDF invoice. No sign-up, nothing stored on a server.",
        h1="Free Invoice Generator", meta="Updated: 2026-12-09 • Works on phone and computer",
        nav=[("gps-time-tracking/", "GPS time tracking"), ("receipt-scanner/", "Receipt scanner"), ("reports/", "Reports"), ("guides/", "All guides")],
        intro="Make a clean PDF invoice in a minute: fill in your business, the customer and the work, and download. Free, no sign-up, no e-mail. Everything stays in your browser; your business details are remembered on this device for the next invoice.",
        from_="From (your business)", fromName="Business name", fromAddr="Street, City, State ZIP", fromContact="Phone · e-mail · license #",
        to="Bill to", toName="Customer name", toAddr="Customer address", job="Job / site address (optional)",
        num="Invoice #", date="Date", due="Due date", currency="Currency",
        cDesc="Description", cQty="Qty / hours", cRate="Rate", cAmt="Amount",
        add="+ Add line", sub="Subtotal", tax="Sales tax", total="Total due",
        notes="Payment details / notes", notesPh="Zelle, bank transfer or check payable to ... Thank you for your business!",
        pdfBtn="⬇ Download PDF invoice", newBtn="New invoice",
        itemPh="Labor, materials, service call...", row1="Labor (hours)", row2="Materials", remove="Remove line",
        loading="Still loading, try again in a second.",
        pdfTitle="INVOICE", yourBiz="Your Business", billTo="BILL TO", site="JOB / SITE", created="Created with Baxilancer · baxilancer.ovh", file="Invoice",
        after1="Invoice downloaded. Next time, skip the typing.",
        after2="Baxilancer, a free app for tradespeople, tracks your hours at each job by itself and turns hours and scanned receipts into the invoice.",
        tipsH="How to fill in an invoice that gets paid",
        tips=["Put the job address and the dates you worked, so there is no \"which job was this?\".",
              "List labor (hours × rate) and materials on separate lines. Clear lines get questioned less than one big number.",
              "Number invoices in order (for example 2026-001) and keep a copy for taxes.",
              "Give a due date and the ways to pay.",
              "Send it the day the job is done."],
        extra='Prefer a file? Get the <a href="/templates/contractor-invoice-template/">Excel and PDF invoice template</a>, or one for your trade: <a href="/templates/plumbing-invoice-template/">plumbing</a> • <a href="/templates/electrical-invoice-template/">electrical</a> • <a href="/templates/hvac-invoice-template/">HVAC</a> • <a href="/templates/handyman-invoice-template/">handyman</a> • <a href="/templates/cleaning-invoice-template/">cleaning</a> • <a href="/templates/landscaping-invoice-template/">landscaping</a> • <a href="/templates/painting-invoice-template/">painting</a>.',
        appH="Invoices without typing: the Baxilancer app",
        app="Save each job address once. The timer starts when you arrive and stops when you leave; snap receipts and the materials go on the right job. At the end, Baxilancer creates the PDF invoice from the tracked hours and materials and you send it from your phone. It also exports customers, invoices and expenses for QuickBooks Online.",
        faq=[("Is this invoice generator free?", "Yes. No sign-up, no e-mail and no watermark on your business details. A small \"Created with Baxilancer\" line sits at the bottom of the PDF."),
             ("Is my data sent anywhere?", "No. The PDF is made in your browser. Your business details are saved only in this browser, so the next invoice is faster. \"New invoice\" clears the customer and lines."),
             ("Can I add sales tax?", "Yes. Enter the tax percentage and the tax and total are calculated. Use 0 where your services are not taxed.")],
        more='More free tools: <a href="/tools/contractor-hourly-rate-calculator/">hourly rate calculator</a> • <a href="/templates/timesheet-template-for-contractors/">timesheet template</a> • <a href="/guides/">trade guides</a>',
        footer='<a href="/">Home</a> • <a href="/guides/">Guides</a> • <a href="/privacy/">Privacy</a> • Contact: <a href="mailto:baxilancer@gmail.com">baxilancer@gmail.com</a>',
    ),
    "sk": dict(
        html_lang="sk-SK", locale="sk-SK", cur="EUR", paper="a4", datefmt="d.m.y",
        title="Faktúra zdarma online: generátor PDF faktúr pre živnostníkov | BAXILANCER",
        desc="Bezplatný online generátor faktúr pre živnostníkov a remeselníkov. Vyplňte prácu, materiál a DPH a stiahnite PDF faktúru. Bez registrácie, nič sa neukladá na server.",
        h1="Faktúra zdarma", meta="Aktualizované: 9. 12. 2026 • Funguje v mobile aj v počítači",
        nav=[("gps-time-tracking/", "GPS meranie času"), ("receipt-scanner/", "Skener bločkov"), ("reports/", "Prehľady"), ("guides/", "Všetky návody")],
        intro="Pripravte prehľadnú PDF faktúru za minútu: vyplňte svoje údaje, odberateľa a prácu a stiahnite ju. Zdarma, bez registrácie a bez e-mailu. Všetko zostáva vo vašom prehliadači a vaše údaje si toto zariadenie zapamätá na ďalšiu faktúru.",
        from_="Dodávateľ (vy)", fromName="Meno / obchodné meno", fromAddr="Ulica, PSČ Mesto", fromContact="IČO · DIČ · telefón · e-mail",
        to="Odberateľ", toName="Meno alebo firma odberateľa", toAddr="Adresa odberateľa (IČO, DIČ)", job="Miesto výkonu práce (voliteľné)",
        num="Číslo faktúry", date="Dátum vystavenia", due="Dátum splatnosti", currency="Mena",
        cDesc="Popis", cQty="Množstvo / hod.", cRate="Cena za jednotku", cAmt="Spolu",
        add="+ Pridať riadok", sub="Medzisúčet", tax="DPH", total="Na úhradu",
        notes="Platobné údaje / poznámka", notesPh="IBAN: SK.. · Variabilný symbol: číslo faktúry · Nie som platiteľ DPH. Ďakujem!",
        pdfBtn="⬇ Stiahnuť PDF faktúru", newBtn="Nová faktúra",
        itemPh="Práca, materiál, výjazd...", row1="Práca (hodiny)", row2="Materiál", remove="Odstrániť riadok",
        loading="Ešte sa načítava, skúste to o sekundu znova.",
        pdfTitle="FAKTÚRA", yourBiz="Vaše meno", billTo="ODBERATEĽ", site="MIESTO VÝKONU", created="Vytvorené v aplikácii Baxilancer · baxilancer.ovh", file="Faktura",
        after1="Faktúra je stiahnutá. Nabudúce si písanie ušetrite.",
        after2="Baxilancer je bezplatná aplikácia pre remeselníkov: sama meria hodiny na každej zákazke a z hodín a naskenovaných bločkov pripraví faktúru.",
        tipsH="Ako vyplniť faktúru, ktorú zaplatia načas",
        tips=["Uveďte adresu zákazky a dni, keď ste pracovali, aby nevznikla otázka „ktorá zákazka to bola?“.",
              "Prácu (hodiny × sadzba) a materiál dajte na samostatné riadky. Prehľadné položky sa spochybňujú menej ako jedna veľká suma.",
              "Číslujte faktúry za sebou (napríklad 2026-001) a kópiu si odložte pre účtovníctvo.",
              "Uveďte splatnosť, IBAN a variabilný symbol.",
              "Ak nie ste platiteľ DPH, nastavte DPH na 0 a do poznámky napíšte „Nie som platiteľ DPH“."],
        extra="",
        appH="Faktúry bez písania: aplikácia Baxilancer",
        app="Adresu zákazky uložíte raz. Časovač sa spustí, keď prídete, a zastaví, keď odídete; odfotené bločky sa priradia k správnej zákazke. Na konci Baxilancer pripraví PDF faktúru z nameraných hodín a materiálu a pošlete ju priamo z mobilu.",
        faq=[("Je tento generátor faktúr zadarmo?", "Áno. Bez registrácie a bez e-mailu. Na spodku PDF je len malý riadok „Vytvorené v aplikácii Baxilancer“."),
             ("Posielajú sa moje údaje niekam?", "Nie. PDF vzniká priamo vo vašom prehliadači. Vaše údaje dodávateľa sa uložia iba v tomto prehliadači, aby ďalšia faktúra bola rýchlejšia. „Nová faktúra“ vymaže odberateľa a položky."),
             ("Môžem pridať DPH?", "Áno. Zadajte sadzbu DPH v percentách a DPH aj celková suma sa vypočítajú. Ak nie ste platiteľ DPH, nechajte 0.")],
        more='Ďalšie čítanie: <a href="/sk/guides/">návody pre živnostníkov</a> • <a href="/sk/reports/">prehľady a export</a>',
        footer='<a href="/sk/">Domov</a> • <a href="/sk/guides/">Návody</a> • <a href="/sk/privacy/">Súkromie</a> • Kontakt: <a href="mailto:baxilancer@gmail.com">baxilancer@gmail.com</a>',
    ),
    "de": dict(
        html_lang="de-DE", locale="de-DE", cur="EUR", paper="a4", datefmt="d.m.y",
        title="Rechnung kostenlos online erstellen: PDF-Rechnungsgenerator für Handwerker | BAXILANCER",
        desc="Kostenloser Online-Rechnungsgenerator für Handwerker und Selbstständige. Arbeit, Material und MwSt. eintragen und PDF-Rechnung herunterladen. Ohne Anmeldung, nichts wird auf einem Server gespeichert.",
        h1="Rechnung kostenlos erstellen", meta="Aktualisiert: 09.12.2026 • Funktioniert auf Handy und Computer",
        nav=[("gps-time-tracking/", "GPS-Zeiterfassung"), ("receipt-scanner/", "Belegscanner"), ("reports/", "Berichte"), ("guides/", "Alle Ratgeber")],
        intro="Erstellen Sie in einer Minute eine saubere PDF-Rechnung: Ihre Firma, den Kunden und die Leistung eintragen und herunterladen. Kostenlos, ohne Anmeldung und ohne E-Mail. Alles bleibt in Ihrem Browser; Ihre Firmendaten merkt sich dieses Gerät für die nächste Rechnung.",
        from_="Rechnungssteller (Sie)", fromName="Name / Firma", fromAddr="Straße, PLZ Ort", fromContact="Steuernummer / USt-IdNr. · Telefon · E-Mail",
        to="Rechnungsempfänger", toName="Name oder Firma des Kunden", toAddr="Adresse des Kunden", job="Leistungsort / Baustelle (optional)",
        num="Rechnungsnr.", date="Rechnungsdatum", due="Fällig am", currency="Währung",
        cDesc="Beschreibung", cQty="Menge / Std.", cRate="Einzelpreis", cAmt="Betrag",
        add="+ Position hinzufügen", sub="Zwischensumme", tax="MwSt.", total="Gesamtbetrag",
        notes="Zahlungsdetails / Hinweise", notesPh="IBAN: DE.. · Verwendungszweck: Rechnungsnummer · Gemäß § 19 UStG wird keine Umsatzsteuer berechnet. Vielen Dank!",
        pdfBtn="⬇ PDF-Rechnung herunterladen", newBtn="Neue Rechnung",
        itemPh="Arbeitszeit, Material, Anfahrt...", row1="Arbeitszeit (Stunden)", row2="Material", remove="Position entfernen",
        loading="Wird noch geladen, bitte gleich noch einmal versuchen.",
        pdfTitle="RECHNUNG", yourBiz="Ihre Firma", billTo="RECHNUNGSEMPFÄNGER", site="LEISTUNGSORT", created="Erstellt mit Baxilancer · baxilancer.ovh", file="Rechnung",
        after1="Rechnung heruntergeladen. Nächstes Mal ohne Tippen.",
        after2="Baxilancer, eine kostenlose App für Handwerker, erfasst Ihre Stunden auf jeder Baustelle automatisch und macht aus Stunden und gescannten Belegen die Rechnung.",
        tipsH="So schreiben Sie eine Rechnung, die pünktlich bezahlt wird",
        tips=["Nennen Sie Leistungsort und Leistungsdatum, damit es keine Rückfragen gibt.",
              "Arbeitszeit (Stunden × Satz) und Material in getrennten Positionen. Klare Positionen werden seltener angezweifelt als eine Pauschalsumme.",
              "Rechnungen fortlaufend nummerieren (zum Beispiel 2026-001) und eine Kopie aufbewahren.",
              "Zahlungsziel und IBAN angeben.",
              "Als Kleinunternehmer MwSt. auf 0 lassen und den Hinweis nach § 19 UStG in die Notiz schreiben."],
        extra="",
        appH="Rechnungen ohne Tippen: die App Baxilancer",
        app="Speichern Sie jede Baustellenadresse einmal. Der Timer startet bei Ankunft und stoppt beim Gehen; fotografierte Belege landen beim richtigen Auftrag. Am Ende erstellt Baxilancer die PDF-Rechnung aus den erfassten Stunden und dem Material, und Sie senden sie direkt vom Handy.",
        faq=[("Ist dieser Rechnungsgenerator kostenlos?", "Ja. Ohne Anmeldung und ohne E-Mail. Unten im PDF steht nur eine kleine Zeile „Erstellt mit Baxilancer“."),
             ("Werden meine Daten irgendwohin gesendet?", "Nein. Das PDF entsteht in Ihrem Browser. Ihre Firmendaten werden nur in diesem Browser gespeichert, damit die nächste Rechnung schneller geht. „Neue Rechnung“ löscht Kunde und Positionen."),
             ("Kann ich MwSt. hinzufügen?", "Ja. Geben Sie den Steuersatz in Prozent ein, Steuer und Gesamtbetrag werden berechnet. Als Kleinunternehmer lassen Sie 0 stehen.")],
        more='Weiterlesen: <a href="/de/guides/">Ratgeber für Handwerker</a> • <a href="/de/reports/">Berichte und Export</a>',
        footer='<a href="/de/">Startseite</a> • <a href="/de/guides/">Ratgeber</a> • <a href="/de/privacy/">Datenschutz</a> • Kontakt: <a href="mailto:baxilancer@gmail.com">baxilancer@gmail.com</a>',
    ),
    "es": dict(
        html_lang="es-ES", locale="es-ES", cur="EUR", paper="a4", datefmt="d/m/y",
        title="Factura gratis online: generador de facturas PDF para autónomos | BAXILANCER",
        desc="Generador de facturas online gratis para autónomos y profesionales de oficios. Añade mano de obra, materiales e IVA y descarga la factura en PDF. Sin registro, nada se guarda en un servidor.",
        h1="Factura gratis", meta="Actualizado: 09/12/2026 • Funciona en el móvil y en el ordenador",
        nav=[("gps-time-tracking/", "Control horario GPS"), ("receipt-scanner/", "Escáner de tickets"), ("reports/", "Informes"), ("guides/", "Todas las guías")],
        intro="Haz una factura en PDF limpia en un minuto: rellena tus datos, el cliente y el trabajo, y descárgala. Gratis, sin registro y sin e-mail. Todo se queda en tu navegador; este dispositivo recuerda tus datos para la próxima factura.",
        from_="Emisor (tú)", fromName="Nombre o empresa", fromAddr="Calle, CP Ciudad", fromContact="NIF · teléfono · e-mail",
        to="Cliente", toName="Nombre o empresa del cliente", toAddr="Dirección del cliente (NIF)", job="Dirección de la obra (opcional)",
        num="N.º de factura", date="Fecha", due="Vencimiento", currency="Moneda",
        cDesc="Descripción", cQty="Cant. / horas", cRate="Precio", cAmt="Importe",
        add="+ Añadir línea", sub="Base imponible", tax="IVA", total="Total a pagar",
        notes="Datos de pago / notas", notesPh="IBAN: ES.. · Concepto: número de factura · ¡Gracias por su confianza!",
        pdfBtn="⬇ Descargar factura PDF", newBtn="Nueva factura",
        itemPh="Mano de obra, materiales, desplazamiento...", row1="Mano de obra (horas)", row2="Materiales", remove="Quitar línea",
        loading="Todavía se está cargando, inténtalo en un segundo.",
        pdfTitle="FACTURA", yourBiz="Tu empresa", billTo="CLIENTE", site="OBRA", created="Creado con Baxilancer · baxilancer.ovh", file="Factura",
        after1="Factura descargada. La próxima vez, sin escribir.",
        after2="Baxilancer, una app gratuita para profesionales de oficios, registra sola tus horas en cada obra y convierte las horas y los tickets escaneados en la factura.",
        tipsH="Cómo hacer una factura que se pague a tiempo",
        tips=["Indica la dirección de la obra y las fechas del trabajo, para evitar el «¿qué trabajo era este?».",
              "Separa la mano de obra (horas × tarifa) y los materiales en líneas distintas. Las líneas claras se discuten menos que una cifra global.",
              "Numera las facturas de forma correlativa (por ejemplo 2026-001) y guarda una copia.",
              "Indica el vencimiento y el IBAN.",
              "Envíala el mismo día que terminas el trabajo."],
        extra="",
        appH="Facturas sin escribir: la app Baxilancer",
        app="Guarda la dirección de cada obra una vez. El temporizador arranca al llegar y se para al irte; los tickets fotografiados van a la obra correcta. Al final, Baxilancer crea la factura PDF con las horas y los materiales registrados y la envías desde el móvil.",
        faq=[("¿Este generador de facturas es gratis?", "Sí. Sin registro y sin e-mail. Al pie del PDF solo aparece una pequeña línea «Creado con Baxilancer»."),
             ("¿Se envían mis datos a algún sitio?", "No. El PDF se crea en tu navegador. Tus datos de emisor se guardan solo en este navegador para que la próxima factura sea más rápida. «Nueva factura» borra el cliente y las líneas."),
             ("¿Puedo añadir IVA?", "Sí. Escribe el porcentaje de IVA y se calculan el impuesto y el total. Deja 0 si tu factura no lleva IVA.")],
        more='Más lectura: <a href="/es/guides/">guías para autónomos</a> • <a href="/es/reports/">informes y exportación</a>',
        footer='<a href="/es/">Inicio</a> • <a href="/es/guides/">Guías</a> • <a href="/es/privacy/">Privacidad</a> • Contacto: <a href="mailto:baxilancer@gmail.com">baxilancer@gmail.com</a>',
    ),
    "pl": dict(
        html_lang="pl-PL", locale="pl-PL", cur="PLN", paper="a4", datefmt="d.m.y",
        title="Darmowa faktura online: generator faktur PDF dla fachowców | BAXILANCER",
        desc="Darmowy generator faktur online dla fachowców i jednoosobowych firm. Wpisz robociznę, materiały i VAT i pobierz fakturę PDF. Bez rejestracji, nic nie jest zapisywane na serwerze.",
        h1="Darmowa faktura", meta="Aktualizacja: 09.12.2026 • Działa na telefonie i komputerze",
        nav=[("gps-time-tracking/", "Czas pracy z GPS"), ("receipt-scanner/", "Skaner paragonów"), ("reports/", "Raporty"), ("guides/", "Wszystkie poradniki")],
        intro="Przygotuj czytelną fakturę PDF w minutę: wpisz swoją firmę, klienta i wykonaną pracę, a potem ją pobierz. Za darmo, bez rejestracji i bez e-maila. Wszystko zostaje w przeglądarce; dane Twojej firmy to urządzenie zapamięta na następną fakturę.",
        from_="Sprzedawca (Ty)", fromName="Nazwa firmy", fromAddr="Ulica, kod pocztowy Miasto", fromContact="NIP · telefon · e-mail",
        to="Nabywca", toName="Nazwa nabywcy", toAddr="Adres nabywcy (NIP)", job="Miejsce wykonania usługi (opcjonalnie)",
        num="Nr faktury", date="Data wystawienia", due="Termin płatności", currency="Waluta",
        cDesc="Opis", cQty="Ilość / godz.", cRate="Cena jedn.", cAmt="Wartość",
        add="+ Dodaj pozycję", sub="Suma netto", tax="VAT", total="Do zapłaty",
        notes="Dane do przelewu / uwagi", notesPh="Nr konta: PL.. · Tytuł przelewu: numer faktury · Zwolnienie z VAT na podstawie art. 113 ust. 1. Dziękuję!",
        pdfBtn="⬇ Pobierz fakturę PDF", newBtn="Nowa faktura",
        itemPh="Robocizna, materiały, dojazd...", row1="Robocizna (godziny)", row2="Materiały", remove="Usuń pozycję",
        loading="Jeszcze się ładuje, spróbuj za sekundę.",
        pdfTitle="FAKTURA", yourBiz="Twoja firma", billTo="NABYWCA", site="MIEJSCE USŁUGI", created="Utworzono w Baxilancer · baxilancer.ovh", file="Faktura",
        after1="Faktura pobrana. Następnym razem bez wpisywania.",
        after2="Baxilancer, darmowa aplikacja dla fachowców, sama liczy godziny na każdym zleceniu i z godzin oraz zeskanowanych paragonów robi fakturę.",
        tipsH="Jak wystawić fakturę, którą klient opłaci na czas",
        tips=["Podaj adres zlecenia i daty pracy, żeby nie było pytania „które to było zlecenie?”.",
              "Robociznę (godziny × stawka) i materiały wpisz w osobnych pozycjach. Czytelne pozycje budzą mniej pytań niż jedna duża kwota.",
              "Numeruj faktury po kolei (na przykład 2026-001) i zachowaj kopię.",
              "Podaj termin płatności i numer konta.",
              "Jeśli korzystasz ze zwolnienia z VAT, zostaw VAT 0 i wpisz podstawę zwolnienia w uwagach."],
        extra="",
        appH="Faktury bez wpisywania: aplikacja Baxilancer",
        app="Adres każdego zlecenia zapisujesz raz. Licznik startuje, gdy przyjeżdżasz, i zatrzymuje się, gdy wyjeżdżasz; sfotografowane paragony trafiają do właściwego zlecenia. Na koniec Baxilancer tworzy fakturę PDF z zapisanych godzin i materiałów, a Ty wysyłasz ją z telefonu.",
        faq=[("Czy ten generator faktur jest darmowy?", "Tak. Bez rejestracji i bez e-maila. Na dole PDF jest tylko mała linijka „Utworzono w Baxilancer”."),
             ("Czy moje dane są gdzieś wysyłane?", "Nie. PDF powstaje w Twojej przeglądarce. Dane sprzedawcy są zapisywane tylko w tej przeglądarce, żeby następna faktura poszła szybciej. „Nowa faktura” czyści nabywcę i pozycje."),
             ("Czy mogę doliczyć VAT?", "Tak. Wpisz stawkę VAT w procentach, a podatek i suma przeliczą się same. Przy zwolnieniu z VAT zostaw 0.")],
        more='Czytaj dalej: <a href="/pl/guides/">poradniki dla fachowców</a> • <a href="/pl/reports/">raporty i eksport</a>',
        footer='<a href="/pl/">Strona główna</a> • <a href="/pl/guides/">Poradniki</a> • <a href="/pl/privacy/">Prywatność</a> • Kontakt: <a href="mailto:baxilancer@gmail.com">baxilancer@gmail.com</a>',
    ),
}

LANGS = ["en", "de", "es", "pl", "sk"]
e = html.escape

JS = r"""
  (function(){
    const C=__CFG__, L=C.L;
    const f=document.getElementById('inv'), rows=document.getElementById('rows'), E=f.elements;
    const KEEP=['fromName','fromAddr','fromContact','tax','notes'], LS='bx_invgen_v1', LSC=LS+'_cur_'+C.lang;
    const cur=()=>E.cur.value||C.cur;
    const money=n=>{try{return new Intl.NumberFormat(C.locale,{style:'currency',currency:cur()}).format(Math.round(n*100)/100)}catch(e){return (Math.round(n*100)/100).toFixed(2)+' '+cur()}};
    const pm=n=>money(n).replace(/[  ]/g,' ');
    const num=v=>{const x=parseFloat(String(v).replace(/\s/g,'').replace(',','.'));return isFinite(x)?x:0};
    function addRow(d={}){
      const tr=document.createElement('tr');
      tr.innerHTML='<td><input class="d"></td><td><input class="q" inputmode="decimal"></td><td><input class="r" inputmode="decimal"></td><td class="a"></td><td><button type="button" class="ig-del">×</button></td>';
      tr.querySelector('.d').placeholder=L.itemPh; tr.querySelector('.ig-del').setAttribute('aria-label',L.remove);
      tr.querySelector('.d').value=d.d||''; tr.querySelector('.q').value=d.q||''; tr.querySelector('.r').value=d.r||'';
      tr.querySelector('.a').textContent=money(0);
      tr.querySelector('.ig-del').onclick=()=>{tr.remove(); calc();};
      rows.appendChild(tr);
    }
    function items(){return [...rows.querySelectorAll('tr')].map(tr=>({d:tr.querySelector('.d').value.trim(),q:num(tr.querySelector('.q').value),r:num(tr.querySelector('.r').value)})).filter(i=>i.d||i.q||i.r)}
    function calc(){
      let sub=0; rows.querySelectorAll('tr').forEach(tr=>{const a=num(tr.querySelector('.q').value)*num(tr.querySelector('.r').value); sub+=a; tr.querySelector('.a').textContent=money(a)});
      const tax=Math.round(sub*num(E.tax.value))/100;
      document.getElementById('sub').textContent=money(sub); document.getElementById('taxAmt').textContent=money(tax); document.getElementById('tot').textContent=money(sub+tax);
      const keep={}; KEEP.forEach(k=>keep[k]=E[k].value); try{localStorage.setItem(LS,JSON.stringify(keep));localStorage.setItem(LSC,cur())}catch(e){}
      return {sub,tax,tot:sub+tax};
    }
    function today(off){const d=new Date(Date.now()+off*864e5);return d.toISOString().slice(0,10)}
    function fresh(){
      ['toName','toAddr','job'].forEach(k=>E[k].value=''); rows.innerHTML='';
      addRow({d:L.row1}); addRow({d:L.row2}); addRow();
      E.date.value=today(0); E.due.value=today(14);
      const n=(parseInt(localStorage.getItem(LS+'_n')||'0',10)||0)+1; E.num.value=new Date().getFullYear()+'-'+String(n).padStart(3,'0');
      calc();
    }
    try{const s=JSON.parse(localStorage.getItem(LS)||'{}'); KEEP.forEach(k=>{if(s[k]!=null)E[k].value=s[k]})}catch(e){}
    try{const c=localStorage.getItem(LSC); if(c&&[...E.cur.options].some(o=>o.value===c))E.cur.value=c}catch(e){}
    fresh();
    f.addEventListener('input',calc); f.addEventListener('change',calc);
    document.getElementById('add').onclick=()=>{addRow(); rows.lastChild.querySelector('.d').focus()};
    document.getElementById('clear').onclick=fresh;
    const fmtD=v=>{if(!v)return '';const [y,m,d]=v.split('-');return C.datefmt.replace('d',d).replace('m',m).replace('y',y)};
    document.getElementById('pdf').onclick=function(){
      if(!window.jspdf||!window.BX_ROBOTO){alert(L.loading);return}
      const {jsPDF}=window.jspdf, doc=new jsPDF({unit:'pt',format:C.paper}), W=doc.internal.pageSize.getWidth(), H=doc.internal.pageSize.getHeight(), M=48, t=calc(), it=items();
      doc.addFileToVFS('Roboto.ttf',window.BX_ROBOTO); doc.addFont('Roboto.ttf','Roboto','normal'); doc.setFont('Roboto','normal');
      const G=[61,100,45], grey=[107,114,128], ink=[17,24,39];
      let bold=false; const B=on=>{bold=on}, col=c=>{doc.setTextColor(...c); doc.setDrawColor(...c)};
      const T=(s,x,y,o)=>{o=Object.assign({},o||{}); if(bold){o.renderingMode='fillThenStroke'; doc.setLineWidth(0.35)} doc.text(s,x,y,o)};
      col(ink); B(true); doc.setFontSize(15); T(E.fromName.value||L.yourBiz,M,64);
      B(false); doc.setFontSize(9); col(grey);
      let y=78; (E.fromAddr.value+'\n'+E.fromContact.value).split('\n').filter(Boolean).forEach(l=>{doc.splitTextToSize(l,W/2-M).forEach(p=>{T(p,M,y);y+=12})});
      col(G); B(true); doc.setFontSize(26); T(L.pdfTitle,W-M,66,{align:'right'});
      doc.setFontSize(9); col(ink); B(false);
      [[L.num,E.num.value],[L.date,fmtD(E.date.value)],[L.due,fmtD(E.due.value)]].forEach((p,i)=>{T(p[0],W-230,90+i*14);T(p[1]||'',W-M,90+i*14,{align:'right'})});
      y=Math.max(y,130)+14; B(true); col(grey); doc.setFontSize(8); T(L.billTo,M,y); if(E.job.value)T(L.site,W/2,y);
      B(false); doc.setFontSize(10); col(ink);
      let y1=y+14; (E.toName.value+'\n'+E.toAddr.value).split('\n').filter(Boolean).forEach(l=>{doc.splitTextToSize(l,W/2-M-10).forEach(p=>{T(p,M,y1);y1+=13})});
      if(E.job.value){doc.splitTextToSize(E.job.value,W/2-M).forEach((l,i)=>T(l,W/2,y+14+i*13))}
      y=Math.max(y1,y+40)+10;
      const cx=[M,W-M-230,W-M-150,W-M]; doc.setFillColor(...G); doc.rect(M,y,W-2*M,20,'F'); col([255,255,255]); B(true); doc.setFontSize(9);
      T(L.cDesc,cx[0]+6,y+13); T(L.cQty,cx[1]+6,y+13); T(L.cRate,cx[2]+6,y+13); T(L.cAmt,cx[3]-6,y+13,{align:'right'});
      y+=20; B(false); col(ink);
      it.forEach(i=>{const lines=doc.splitTextToSize(i.d||'-',cx[1]-cx[0]-12), h=Math.max(20,lines.length*12+8);
        if(y+h>H-170){doc.addPage();y=M}
        col(ink); T(lines,cx[0]+6,y+13); T(i.q?String(i.q).replace('.',C.locale==='en-US'?'.':','):'',cx[1]+6,y+13); T(i.r?pm(i.r):'',cx[2]+6,y+13); T(pm(i.q*i.r),cx[3]-6,y+13,{align:'right'});
        y+=h; doc.setDrawColor(215,215,215); doc.setLineWidth(0.5); doc.line(M,y,W-M,y)});
      y+=18; col(ink); [[L.sub,pm(t.sub)],[L.tax+' ('+String(num(E.tax.value)).replace('.',C.locale==='en-US'?'.':',')+' %)',pm(t.tax)]].forEach(p=>{T(p[0],W-230,y);T(p[1],W-M,y,{align:'right'});y+=15});
      B(true); doc.setFontSize(12); col(G); T(L.total,W-230,y+4); T(pm(t.tot),W-M,y+4,{align:'right'});
      y+=34; B(false); if(E.notes.value){doc.setFontSize(9.5);col(ink);T(doc.splitTextToSize(E.notes.value,W-2*M),M,y)}
      const n=doc.getNumberOfPages(); doc.setPage(n); doc.setFontSize(7.5); B(false); col(grey);
      doc.textWithLink(L.created,M,H-22,{url:'https://www.baxilancer.ovh'+C.home+'?utm_source=invoice_generator&utm_medium=pdf&utm_campaign=created_with'});
      doc.save(L.file+'-'+(E.num.value||'1').replace(/[^\w-]+/g,'_')+'.pdf');
      try{const k=LS+'_n';localStorage.setItem(k,String((parseInt(localStorage.getItem(k)||'0',10)||0)+1))}catch(e){}
      const a=document.getElementById('after'); a.style.display='flex'; a.scrollIntoView({behavior:'smooth',block:'center'});
      if(window.bxCount)window.bxCount({event:'invoice_pdf',source:'invoice_generator',medium:'web',campaign:C.lang});
    };
  })();
"""


def build(lang):
    t = T[lang]
    url = SITE + path(lang)
    h = home(lang)
    alts = "\n".join(f'  <link rel="alternate" href="{SITE}{path(l)}" hreflang="{l}" />' for l in LANGS)
    alts += f'\n  <link rel="alternate" href="{SITE}{path("en")}" hreflang="x-default" />'
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
        ensure_ascii=False, indent=2)
    page_ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "headline": t["h1"], "inLanguage": t["html_lang"],
                          "datePublished": DATE, "dateModified": DATE,
                          "publisher": {"@type": "Organization", "name": "BAXILANCER", "url": SITE + "/",
                                        "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}},
                          "mainEntityOfPage": {"@type": "WebPage", "@id": url}}, ensure_ascii=False, indent=2)
    nav = "\n".join(f'        <a href="{h}{p}">{e(n)}</a>' for p, n in t["nav"])
    opts = "".join(f'<option{" selected" if c == t["cur"] else ""}>{c}</option>' for c in CURRENCIES)
    cfg = dict(lang=lang, locale=t["locale"], cur=t["cur"], paper=t["paper"], datefmt=t["datefmt"], home=h,
               L={k: t[k] for k in ["itemPh", "row1", "row2", "remove", "loading", "pdfTitle", "yourBiz", "billTo", "site",
                                    "created", "file", "num", "date", "due", "cDesc", "cQty", "cRate", "cAmt", "sub", "tax", "total"]})
    js = JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/"))
    tips = "\n".join(f"      <li>{e(x)}</li>" for x in t["tips"])
    faq = "\n".join(f"    <h3>{e(q)}</h3>\n    <p>{e(a)}</p>" for q, a in t["faq"])
    extra = f"\n    <p>{t['extra']}</p>\n" if t["extra"] else ""
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script src="/assets/lang.js" defer></script>
  <link rel="stylesheet" href="/assets/footer.css" />
  <script src="/assets/footer.js?v=inv5" defer></script>

  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['desc'])}" />
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1" />
  <link rel="canonical" href="{url}" />

{alts}

  <!-- Favicon & app icons -->
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="shortcut icon" href="/favicon.ico" />
  <link rel="icon" type="image/png" href="/favicon.png" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png" />
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png" />
  <link rel="icon" type="image/png" sizes="256x256" href="/favicon-256x256.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <meta name="theme-color" content="#3D642D" />

  <!-- Open Graph -->
  <meta property="og:title" content="{e(t['title'])}" />
  <meta property="og:description" content="{e(t['desc'])}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="BAXILANCER" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}/logo.png" />

  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(t['title'])}" />
  <meta name="twitter:description" content="{e(t['desc'])}" />
  <meta name="twitter:image" content="{SITE}/logo.png" />

  <!-- Structured data -->
  <script type="application/ld+json">
{page_ld}
  </script>
  <script type="application/ld+json">
{faq_ld}
  </script>

{CSS}  <link rel="stylesheet" href="/assets/modern.css?v=1" />
  <script src="/assets/modern.js?v=3" defer></script>
</head>
<body>

<header>
  <div class="header-inner">
    <div class="top">
      <a class="brand" href="{h}">
        <img src="/favicon-192x192.png" alt="BAXILANCER logo" class="logo-icon" width="72" height="72">
        <div class="logo-text"><span>BAXI</span>LANCER</div>
      </a>

      <div class="nav">
{nav}
      </div>
    </div>

    <div class="title">
      <h1>{e(t['h1'])}</h1>
      <div class="meta">{e(t['meta'])}</div>
    </div>
  </div>
</header>

<main>
  <article>
    <p>
      {e(t['intro'])}
    </p>

    <form id="inv" class="ig" autocomplete="on" onsubmit="return false">
      <div class="ig-grid">
        <fieldset>
          <legend>{e(t['from_'])}</legend>
          <input name="fromName" placeholder="{e(t['fromName'])}" />
          <textarea name="fromAddr" rows="2" placeholder="{e(t['fromAddr'])}"></textarea>
          <input name="fromContact" placeholder="{e(t['fromContact'])}" />
        </fieldset>
        <fieldset>
          <legend>{e(t['to'])}</legend>
          <input name="toName" placeholder="{e(t['toName'])}" />
          <textarea name="toAddr" rows="2" placeholder="{e(t['toAddr'])}"></textarea>
          <input name="job" placeholder="{e(t['job'])}" />
        </fieldset>
      </div>
      <div class="ig-row4">
        <label>{e(t['num'])}<input name="num" /></label>
        <label>{e(t['date'])}<input name="date" type="date" /></label>
        <label>{e(t['due'])}<input name="due" type="date" /></label>
        <label>{e(t['currency'])}<select name="cur">{opts}</select></label>
      </div>

      <table class="ig-items">
        <thead><tr><th>{e(t['cDesc'])}</th><th>{e(t['cQty'])}</th><th>{e(t['cRate'])}</th><th>{e(t['cAmt'])}</th><th></th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
      <button type="button" id="add" class="ig-btn ig-light">{e(t['add'])}</button>

      <div class="ig-totals">
        <div><span>{e(t['sub'])}</span><b id="sub"></b></div>
        <div><span>{e(t['tax'])} <input name="tax" type="number" min="0" step="0.01" value="0" style="width:70px" /> %</span><b id="taxAmt"></b></div>
        <div class="ig-total"><span>{e(t['total'])}</span><b id="tot"></b></div>
      </div>

      <label class="ig-block">{e(t['notes'])}
        <textarea name="notes" rows="2" placeholder="{e(t['notesPh'])}"></textarea>
      </label>

      <div class="ig-actions">
        <button type="button" id="pdf" class="ig-btn">{e(t['pdfBtn'])}</button>
        <button type="button" id="clear" class="ig-btn ig-light">{e(t['newBtn'])}</button>
      </div>
    </form>

    <div id="after" class="callout" style="display:none;flex-direction:column;align-items:center;gap:12px;text-align:center;">
      <p style="margin:0;font-weight:bold;">{e(t['after1'])}</p>
      <p style="margin:0;">{e(t['after2'])}</p>
      <div style="display:flex;gap:16px;justify-content:center;align-items:center;flex-wrap:wrap;">
        <a href="https://apps.apple.com/us/app/baxilancer/id6757809629" target="_blank" rel="noopener noreferrer"><img src="https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/en-us?size=250x83&amp;releaseDate=1711929600" alt="Download on the App Store" style="height:44px;border-radius:6px;transform:translateY(2px);"></a>
        <a href="https://play.google.com/store/apps/details?id=com.tomakles.baxilancer" target="_blank" style="display:flex;align-items:center;" title="Get it on Google Play"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Google Play" style="height:64px;"></a>
      </div>
    </div>

    <h2>{e(t['tipsH'])}</h2>
    <ul>
{tips}
    </ul>{extra}
    <h2>{e(t['appH'])}</h2>
    <p>
      {e(t['app'])}
    </p>

    <h2>FAQ</h2>
{faq}

    <p>
      {t['more']}
    </p>
  </article>

  <style>
    .ig fieldset{{border:1px solid var(--border-grey);border-radius:12px;padding:12px;margin:0;display:flex;flex-direction:column;gap:8px}}
    .ig legend{{font-weight:700;color:var(--primary-green-dark);padding:0 4px}}
    .ig input,.ig textarea,.ig select{{font:inherit;padding:8px 10px;border:1px solid var(--border-grey);border-radius:8px;width:100%;background:#fff}}
    .ig-grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}}
    .ig-row4{{display:grid;grid-template-columns:repeat(3,1fr) 110px;gap:12px;margin-bottom:14px}}
    .ig-row4 label,.ig-block{{display:flex;flex-direction:column;gap:4px;font-size:13px;font-weight:600;color:var(--text-muted)}}
    .ig-block{{margin:14px 0}}
    .ig-items{{width:100%;border-collapse:collapse;margin-bottom:8px}}
    .ig-items th{{background:var(--primary-green);color:#fff;font-size:13px;text-align:left;padding:8px}}
    .ig-items td{{padding:4px;border-bottom:1px solid var(--border-grey)}}
    .ig-items td:nth-child(2),.ig-items td:nth-child(3){{width:110px}}
    .ig-items td:nth-child(4){{width:120px;text-align:right;font-weight:600}}
    .ig-items td:nth-child(5){{width:36px}}
    .ig-del{{border:0;background:none;font-size:18px;cursor:pointer;color:#9ca3af}}
    .ig-totals{{margin-left:auto;max-width:340px;display:flex;flex-direction:column;gap:6px;margin-top:10px}}
    .ig-totals div{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
    .ig-total{{font-size:18px;color:var(--primary-green-dark);border-top:2px solid var(--primary-green);padding-top:6px}}
    .ig-btn{{font:inherit;font-weight:700;padding:12px 18px;border-radius:999px;border:0;background:var(--primary-green);color:#fff;cursor:pointer}}
    .ig-light{{background:#fff;color:var(--primary-green);border:1px solid var(--border-grey);padding:8px 14px}}
    .ig-actions{{display:flex;gap:12px;flex-wrap:wrap;align-items:center}}
    @media (max-width:640px){{.ig-grid{{grid-template-columns:1fr}}.ig-row4{{grid-template-columns:1fr 1fr}}.ig-items td:nth-child(2),.ig-items td:nth-child(3),.ig-items td:nth-child(4){{width:70px}}}}
  </style>
  <script src="/assets/vendor/jspdf-4.2.1.umd.min.js" defer></script>
  <script src="/assets/vendor/roboto-latin-ext.js" defer></script>
  <script>{js}  </script>
</main>

<footer>
  © 2026 BAXILANCER • {t['footer']}
</footer>

</body>
</html>
"""


for lang in LANGS:
    out = os.path.join(ROOT, path(lang).strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(build(lang))
    print("wrote", out)
