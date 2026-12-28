#!/usr/bin/env python3
"""Builds the free invoice generator page in every site language.

Run from the site root:  python3 scripts/build_tools.py
Writes the free tools section (hub, invoice, estimate, time card) in every language.
Edit the texts here, not in the generated pages.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.gocharlieapp.com"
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
        title="Free Invoice Generator for Contractors: Make a PDF Invoice Online | Go Charlie",
        desc="Free online invoice generator for contractors and freelancers. Fill in labor, materials and sales tax and download a PDF invoice. No sign-up, nothing stored on a server.",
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
        pdfTitle="INVOICE", yourBiz="Your Business", billTo="BILL TO", site="JOB / SITE", created="Created with Go Charlie · gocharlieapp.com", file="Invoice",
        after1="Invoice downloaded. Next time, skip the typing.",
        after2="Go Charlie, an app for people who work on the go, tracks your hours at each job by itself and turns hours and scanned receipts into the invoice.",
        tipsH="How to fill in an invoice that gets paid",
        tips=["Put the job address and the dates you worked, so there is no \"which job was this?\".",
              "List labor (hours × rate) and materials on separate lines. Clear lines get questioned less than one big number.",
              "Number invoices in order (for example 2026-001) and keep a copy for taxes.",
              "Give a due date and the ways to pay.",
              "Send it the day the job is done."],
        extra='Prefer a file? Get the <a href="/templates/contractor-invoice-template/">Excel and PDF invoice template</a>, or one for your trade: <a href="/templates/plumbing-invoice-template/">plumbing</a> • <a href="/templates/electrical-invoice-template/">electrical</a> • <a href="/templates/hvac-invoice-template/">HVAC</a> • <a href="/templates/handyman-invoice-template/">handyman</a> • <a href="/templates/cleaning-invoice-template/">cleaning</a> • <a href="/templates/landscaping-invoice-template/">landscaping</a> • <a href="/templates/painting-invoice-template/">painting</a>.',
        appH="Invoices without typing: the Go Charlie app",
        app="Save each job address once. The timer starts when you arrive and stops when you leave; snap receipts and the materials go on the right job. At the end, Go Charlie creates the PDF invoice from the tracked hours and materials and you send it from your phone. It also exports customers, invoices and expenses for QuickBooks Online.",
        faq=[("Is this invoice generator free?", "Yes. No sign-up, no e-mail and no watermark on your business details. A small \"Created with Go Charlie\" line sits at the bottom of the PDF."),
             ("Is my data sent anywhere?", "No. The PDF is made in your browser. Your business details are saved only in this browser, so the next invoice is faster. \"New invoice\" clears the customer and lines."),
             ("Can I add sales tax?", "Yes. Enter the tax percentage and the tax and total are calculated. Use 0 where your services are not taxed.")],
        more='More free tools: <a href="/tools/contractor-hourly-rate-calculator/">hourly rate calculator</a> • <a href="/templates/timesheet-template-for-contractors/">timesheet template</a> • <a href="/guides/">trade guides</a>',
        footer='<a href="/">Home</a> • <a href="/guides/">Guides</a> • <a href="/privacy/">Privacy</a> • Contact: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
    ),
    "sk": dict(
        html_lang="sk-SK", locale="sk-SK", cur="EUR", paper="a4", datefmt="d.m.y",
        title="Faktúra zdarma online: generátor PDF faktúr pre živnostníkov | Go Charlie",
        desc="Bezplatný online generátor faktúr pre živnostníkov a freelancerov. Vyplňte prácu, materiál a DPH a stiahnite PDF faktúru. Bez registrácie, nič sa neukladá na server.",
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
        pdfTitle="FAKTÚRA", yourBiz="Vaše meno", billTo="ODBERATEĽ", site="MIESTO VÝKONU", created="Vytvorené v aplikácii Go Charlie · gocharlieapp.com", file="Faktura",
        after1="Faktúra je stiahnutá. Nabudúce si písanie ušetrite.",
        after2="Go Charlie je aplikácia pre prácu v teréne aj u klientov: sama meria hodiny na každej zákazke a z hodín a naskenovaných bločkov pripraví faktúru.",
        tipsH="Ako vyplniť faktúru, ktorú zaplatia načas",
        tips=["Uveďte adresu zákazky a dni, keď ste pracovali, aby nevznikla otázka „ktorá zákazka to bola?“.",
              "Prácu (hodiny × sadzba) a materiál dajte na samostatné riadky. Prehľadné položky sa spochybňujú menej ako jedna veľká suma.",
              "Číslujte faktúry za sebou (napríklad 2026-001) a kópiu si odložte pre účtovníctvo.",
              "Uveďte splatnosť, IBAN a variabilný symbol.",
              "Ak nie ste platiteľ DPH, nastavte DPH na 0 a do poznámky napíšte „Nie som platiteľ DPH“."],
        extra="",
        appH="Faktúry bez písania: aplikácia Go Charlie",
        app="Adresu zákazky uložíte raz. Časovač sa spustí, keď prídete, a zastaví, keď odídete; odfotené bločky sa priradia k správnej zákazke. Na konci Go Charlie pripraví PDF faktúru z nameraných hodín a materiálu a pošlete ju priamo z mobilu.",
        faq=[("Je tento generátor faktúr zadarmo?", "Áno. Bez registrácie a bez e-mailu. Na spodku PDF je len malý riadok „Vytvorené v aplikácii Go Charlie“."),
             ("Posielajú sa moje údaje niekam?", "Nie. PDF vzniká priamo vo vašom prehliadači. Vaše údaje dodávateľa sa uložia iba v tomto prehliadači, aby ďalšia faktúra bola rýchlejšia. „Nová faktúra“ vymaže odberateľa a položky."),
             ("Môžem pridať DPH?", "Áno. Zadajte sadzbu DPH v percentách a DPH aj celková suma sa vypočítajú. Ak nie ste platiteľ DPH, nechajte 0.")],
        more='Ďalšie čítanie: <a href="/sk/guides/">návody pre živnostníkov</a> • <a href="/sk/reports/">prehľady a export</a>',
        footer='<a href="/sk/">Domov</a> • <a href="/sk/guides/">Návody</a> • <a href="/sk/privacy/">Súkromie</a> • Kontakt: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
    ),
    "de": dict(
        html_lang="de-DE", locale="de-DE", cur="EUR", paper="a4", datefmt="d.m.y",
        title="Rechnung kostenlos online erstellen: PDF-Rechnungsgenerator für Dienstleister | Go Charlie",
        desc="Kostenloser Online-Rechnungsgenerator für Selbstständige und Dienstleister. Arbeit, Material und MwSt. eintragen und PDF-Rechnung herunterladen. Ohne Anmeldung, nichts wird auf einem Server gespeichert.",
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
        pdfTitle="RECHNUNG", yourBiz="Ihre Firma", billTo="RECHNUNGSEMPFÄNGER", site="LEISTUNGSORT", created="Erstellt mit Go Charlie · gocharlieapp.com", file="Rechnung",
        after1="Rechnung heruntergeladen. Nächstes Mal ohne Tippen.",
        after2="Go Charlie, eine App für die mobile Zeiterfassung, erfasst Ihre Stunden auf jeder Baustelle automatisch und macht aus Stunden und gescannten Belegen die Rechnung.",
        tipsH="So schreiben Sie eine Rechnung, die pünktlich bezahlt wird",
        tips=["Nennen Sie Leistungsort und Leistungsdatum, damit es keine Rückfragen gibt.",
              "Arbeitszeit (Stunden × Satz) und Material in getrennten Positionen. Klare Positionen werden seltener angezweifelt als eine Pauschalsumme.",
              "Rechnungen fortlaufend nummerieren (zum Beispiel 2026-001) und eine Kopie aufbewahren.",
              "Zahlungsziel und IBAN angeben.",
              "Als Kleinunternehmer MwSt. auf 0 lassen und den Hinweis nach § 19 UStG in die Notiz schreiben."],
        extra="",
        appH="Rechnungen ohne Tippen: die App Go Charlie",
        app="Speichern Sie jede Baustellenadresse einmal. Der Timer startet bei Ankunft und stoppt beim Gehen; fotografierte Belege landen beim richtigen Auftrag. Am Ende erstellt Go Charlie die PDF-Rechnung aus den erfassten Stunden und dem Material, und Sie senden sie direkt vom Handy.",
        faq=[("Ist dieser Rechnungsgenerator kostenlos?", "Ja. Ohne Anmeldung und ohne E-Mail. Unten im PDF steht nur eine kleine Zeile „Erstellt mit Go Charlie“."),
             ("Werden meine Daten irgendwohin gesendet?", "Nein. Das PDF entsteht in Ihrem Browser. Ihre Firmendaten werden nur in diesem Browser gespeichert, damit die nächste Rechnung schneller geht. „Neue Rechnung“ löscht Kunde und Positionen."),
             ("Kann ich MwSt. hinzufügen?", "Ja. Geben Sie den Steuersatz in Prozent ein, Steuer und Gesamtbetrag werden berechnet. Als Kleinunternehmer lassen Sie 0 stehen.")],
        more='Weiterlesen: <a href="/de/guides/">Ratgeber für Dienstleister</a> • <a href="/de/reports/">Berichte und Export</a>',
        footer='<a href="/de/">Startseite</a> • <a href="/de/guides/">Ratgeber</a> • <a href="/de/privacy/">Datenschutz</a> • Kontakt: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
    ),
    "es": dict(
        html_lang="es-ES", locale="es-ES", cur="EUR", paper="a4", datefmt="d/m/y",
        title="Factura gratis online: generador de facturas PDF para autónomos | Go Charlie",
        desc="Generador de facturas online gratis para autónomos y freelancers. Añade mano de obra, materiales e IVA y descarga la factura en PDF. Sin registro, nada se guarda en un servidor.",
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
        pdfTitle="FACTURA", yourBiz="Tu empresa", billTo="CLIENTE", site="OBRA", created="Creado con Go Charlie · gocharlieapp.com", file="Factura",
        after1="Factura descargada. La próxima vez, sin escribir.",
        after2="Go Charlie, una app de control horario para trabajo en movilidad, registra sola tus horas en cada obra y convierte las horas y los tickets escaneados en la factura.",
        tipsH="Cómo hacer una factura que se pague a tiempo",
        tips=["Indica la dirección de la obra y las fechas del trabajo, para evitar el «¿qué trabajo era este?».",
              "Separa la mano de obra (horas × tarifa) y los materiales en líneas distintas. Las líneas claras se discuten menos que una cifra global.",
              "Numera las facturas de forma correlativa (por ejemplo 2026-001) y guarda una copia.",
              "Indica el vencimiento y el IBAN.",
              "Envíala el mismo día que terminas el trabajo."],
        extra="",
        appH="Facturas sin escribir: la app Go Charlie",
        app="Guarda la dirección de cada obra una vez. El temporizador arranca al llegar y se para al irte; los tickets fotografiados van a la obra correcta. Al final, Go Charlie crea la factura PDF con las horas y los materiales registrados y la envías desde el móvil.",
        faq=[("¿Este generador de facturas es gratis?", "Sí. Sin registro y sin e-mail. Al pie del PDF solo aparece una pequeña línea «Creado con Go Charlie»."),
             ("¿Se envían mis datos a algún sitio?", "No. El PDF se crea en tu navegador. Tus datos de emisor se guardan solo en este navegador para que la próxima factura sea más rápida. «Nueva factura» borra el cliente y las líneas."),
             ("¿Puedo añadir IVA?", "Sí. Escribe el porcentaje de IVA y se calculan el impuesto y el total. Deja 0 si tu factura no lleva IVA.")],
        more='Más lectura: <a href="/es/guides/">guías para autónomos</a> • <a href="/es/reports/">informes y exportación</a>',
        footer='<a href="/es/">Inicio</a> • <a href="/es/guides/">Guías</a> • <a href="/es/privacy/">Privacidad</a> • Contacto: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
    ),
    "pl": dict(
        html_lang="pl-PL", locale="pl-PL", cur="PLN", paper="a4", datefmt="d.m.y",
        title="Darmowa faktura online: generator faktur PDF dla pracujących w terenie | Go Charlie",
        desc="Darmowy generator faktur online dla jednoosobowych firm i freelancerów. Wpisz robociznę, materiały i VAT i pobierz fakturę PDF. Bez rejestracji, nic nie jest zapisywane na serwerze.",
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
        pdfTitle="FAKTURA", yourBiz="Twoja firma", billTo="NABYWCA", site="MIEJSCE USŁUGI", created="Utworzono w Go Charlie · gocharlieapp.com", file="Faktura",
        after1="Faktura pobrana. Następnym razem bez wpisywania.",
        after2="Go Charlie, aplikacja dla pracujących w terenie, sama liczy godziny na każdym zleceniu i z godzin oraz zeskanowanych paragonów robi fakturę.",
        tipsH="Jak wystawić fakturę, którą klient opłaci na czas",
        tips=["Podaj adres zlecenia i daty pracy, żeby nie było pytania „które to było zlecenie?”.",
              "Robociznę (godziny × stawka) i materiały wpisz w osobnych pozycjach. Czytelne pozycje budzą mniej pytań niż jedna duża kwota.",
              "Numeruj faktury po kolei (na przykład 2026-001) i zachowaj kopię.",
              "Podaj termin płatności i numer konta.",
              "Jeśli korzystasz ze zwolnienia z VAT, zostaw VAT 0 i wpisz podstawę zwolnienia w uwagach."],
        extra="",
        appH="Faktury bez wpisywania: aplikacja Go Charlie",
        app="Adres każdego zlecenia zapisujesz raz. Licznik startuje, gdy przyjeżdżasz, i zatrzymuje się, gdy wyjeżdżasz; sfotografowane paragony trafiają do właściwego zlecenia. Na koniec Go Charlie tworzy fakturę PDF z zapisanych godzin i materiałów, a Ty wysyłasz ją z telefonu.",
        faq=[("Czy ten generator faktur jest darmowy?", "Tak. Bez rejestracji i bez e-maila. Na dole PDF jest tylko mała linijka „Utworzono w Go Charlie”."),
             ("Czy moje dane są gdzieś wysyłane?", "Nie. PDF powstaje w Twojej przeglądarce. Dane sprzedawcy są zapisywane tylko w tej przeglądarce, żeby następna faktura poszła szybciej. „Nowa faktura” czyści nabywcę i pozycje."),
             ("Czy mogę doliczyć VAT?", "Tak. Wpisz stawkę VAT w procentach, a podatek i suma przeliczą się same. Przy zwolnieniu z VAT zostaw 0.")],
        more='Czytaj dalej: <a href="/pl/guides/">poradniki dla pracujących w terenie</a> • <a href="/pl/reports/">raporty i eksport</a>',
        footer='<a href="/pl/">Strona główna</a> • <a href="/pl/guides/">Poradniki</a> • <a href="/pl/privacy/">Prywatność</a> • Kontakt: <a href="mailto:hello@gocharlieapp.com">hello@gocharlieapp.com</a>',
    ),
}

LANGS = ["en", "de", "es", "pl", "sk"]
e = html.escape

JS = r"""
  (function(){
    const C=__CFG__, L=C.L;
    const f=document.getElementById('inv'), rows=document.getElementById('rows'), E=f.elements;
    const KEEP=C.kind==='invoice'?['fromName','fromAddr','fromContact','tax','notes']:['fromName','fromAddr','fromContact','tax'], LS='bx_invgen_v1', LSC=LS+'_cur_'+C.lang, LSN=C.kind==='invoice'?LS+'_n':LS+'_est_n';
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
      const n=(parseInt(localStorage.getItem(LSN)||'0',10)||0)+1; E.num.value=C.numPrefix+new Date().getFullYear()+'-'+String(n).padStart(3,'0');
      calc();
    }
    try{const s=JSON.parse(localStorage.getItem(LS)||'{}'); KEEP.forEach(k=>{if(s[k]!=null)E[k].value=s[k]})}catch(e){}
    try{const c=localStorage.getItem(LSC); if(c&&[...E.cur.options].some(o=>o.value===c))E.cur.value=c}catch(e){}
    fresh();
    const IMP='bx_est_to_inv';
    if(C.kind==='invoice'){try{const d=JSON.parse(localStorage.getItem(IMP)||'null'); if(d){localStorage.removeItem(IMP);
      ['toName','toAddr','job','tax','notes'].forEach(k=>{if(d[k]!=null)E[k].value=d[k]}); if(d.cur&&[...E.cur.options].some(o=>o.value===d.cur))E.cur.value=d.cur;
      if(d.items&&d.items.length){rows.innerHTML=''; d.items.forEach(i=>addRow({d:i.d,q:i.q||'',r:i.r||''}))} calc();}}catch(e){}}
    const ti=document.getElementById('toinv'); if(ti)ti.onclick=()=>{calc();
      try{localStorage.setItem(IMP,JSON.stringify({toName:E.toName.value,toAddr:E.toAddr.value,job:E.job.value,tax:E.tax.value,notes:'',cur:E.cur.value,items:items()}))}catch(e){}
      location.href=C.invoiceUrl;};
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
      doc.textWithLink(L.created,M,H-22,{url:'https://www.gocharlieapp.com'+C.home+'?utm_source='+C.kind+'_generator&utm_medium=pdf&utm_campaign=created_with'});
      doc.save(L.file+'-'+(E.num.value||'1').replace(/[^\w-]+/g,'_')+'.pdf');
      try{const k=LSN;localStorage.setItem(k,String((parseInt(localStorage.getItem(k)||'0',10)||0)+1))}catch(e){}
      const a=document.getElementById('after'); a.style.display='flex'; a.scrollIntoView({behavior:'smooth',block:'center'});
      if(window.bxCount)window.bxCount(C.kind==='invoice'?{event:'invoice_pdf',source:'invoice_generator',medium:'web',campaign:C.lang}:{event:'tool_pdf',source:'estimate_generator',medium:'web',campaign:C.lang});
    };
  })();
"""



# ---------------------------------------------------------------- tools section: tabs, estimate texts, time card, hub

TOOLS = [("invoice", "tools/invoice-generator/"), ("estimate", "tools/estimate-generator/"), ("timecard", "tools/time-card-calculator/")]
TABS = {
    "en": dict(invoice="🧾 Invoice", estimate="📝 Estimate", timecard="⏱ Time card", all="All free tools",
               hubTitle="Free Tools for Contractors: Invoice, Estimate and Time Card | Go Charlie",
               hubDesc="Free online tools for contractors and freelancers: invoice generator, estimate generator, time card calculator, hourly rate calculator and templates. No sign-up.",
               hubH1="Free tools for contractors", hubMeta="No sign-up • Works on phone and computer • Nothing stored on a server",
               hubIntro="Small tools for the paperwork around a job. They are free, need no account and run in your browser.",
               invoiceD="Fill in labor, materials and tax and download a PDF invoice.",
               estimateD="Send a PDF estimate before the job, then turn it into an invoice in one click.",
               timecardD="Add up the hours for the week, with breaks and overtime, and download a PDF time card.",
               open="Open", moreH="Templates and calculators",
               more='<a href="/guides/how-much-to-charge-per-hour/">How much to charge per hour (rates by trade + calculator)</a> • <a href="/tools/contractor-hourly-rate-calculator/">Job hourly rate calculator</a> • <a href="/templates/contractor-invoice-template/">Invoice template (Excel, PDF)</a> • <a href="/templates/timesheet-template-for-contractors/">Timesheet template</a> • Trade invoice templates: <a href="/templates/plumbing-invoice-template/">plumbing</a>, <a href="/templates/electrical-invoice-template/">electrical</a>, <a href="/templates/hvac-invoice-template/">HVAC</a>, <a href="/templates/handyman-invoice-template/">handyman</a>, <a href="/templates/cleaning-invoice-template/">cleaning</a>, <a href="/templates/landscaping-invoice-template/">landscaping</a>, <a href="/templates/painting-invoice-template/">painting</a>',
               appH="Or let the app do it", app="Go Charlie, an app for people who work on the go, tracks your hours at each job by GPS, keeps the receipts with the job and makes the invoice from them."),
    "sk": dict(invoice="🧾 Faktúra", estimate="📝 Cenová ponuka", timecard="⏱ Kalkulačka hodín", all="Všetky nástroje",
               hubTitle="Nástroje zdarma pre živnostníkov: faktúra, cenová ponuka, výkaz hodín | Go Charlie",
               hubDesc="Bezplatné online nástroje pre živnostníkov a freelancerov: faktúra, cenová ponuka a kalkulačka odpracovaných hodín v PDF. Bez registrácie.",
               hubH1="Nástroje zdarma pre živnostníkov", hubMeta="Bez registrácie • V mobile aj v počítači • Nič sa neukladá na server",
               hubIntro="Malé pomocníky na papierovačky okolo zákazky. Sú zadarmo, nepotrebujú účet a bežia priamo vo vašom prehliadači.",
               invoiceD="Vyplňte prácu, materiál a DPH a stiahnite PDF faktúru.",
               estimateD="Pošlite zákazníkovi cenovú ponuku v PDF a po dohode z nej jedným klikom spravte faktúru.",
               timecardD="Sčítajte odpracované hodiny za týždeň aj s prestávkami a nadčasmi a stiahnite výkaz v PDF.",
               open="Otvoriť", moreH="", more="",
               appH="Alebo to nechajte na appku", app="Go Charlie je aplikácia pre prácu v teréne aj u klientov: cez GPS meria hodiny na každej zákazke, bločky ukladá k zákazke a pripraví z nich faktúru."),
    "de": dict(invoice="🧾 Rechnung", estimate="📝 Angebot", timecard="⏱ Stundenrechner", all="Alle Tools",
               hubTitle="Gratis-Tools für Dienstleister: Rechnung, Angebot und Stundenzettel | Go Charlie",
               hubDesc="Kostenlose Online-Tools für Selbstständige und Dienstleister: Rechnung, Angebot und Stundenrechner als PDF. Ohne Anmeldung.",
               hubH1="Gratis-Tools für Dienstleister", hubMeta="Ohne Anmeldung • Auf Handy und Computer • Nichts wird auf einem Server gespeichert",
               hubIntro="Kleine Helfer für den Papierkram rund um den Auftrag. Kostenlos, ohne Konto, direkt im Browser.",
               invoiceD="Arbeit, Material und MwSt. eintragen und PDF-Rechnung herunterladen.",
               estimateD="Ein Angebot als PDF schicken und es nach der Zusage mit einem Klick in eine Rechnung verwandeln.",
               timecardD="Die Stunden der Woche mit Pausen und Überstunden zusammenrechnen und als PDF-Stundenzettel herunterladen.",
               open="Öffnen", moreH="Lieber zum Ausdrucken?",
               more='Die kostenlose <a href="/de/vorlagen/stundenzettel-vorlage/">Stundenzettel-Vorlage</a> gibt es als Excel, das Stunden und Betrag selbst ausrechnet, und als PDF zum Ausdrucken.',
               appH="Oder die App macht es", app="Go Charlie, eine App für die mobile Zeiterfassung, erfasst die Stunden auf jeder Baustelle per GPS, ordnet Belege dem Auftrag zu und erstellt daraus die Rechnung."),
    "es": dict(invoice="🧾 Factura", estimate="📝 Presupuesto", timecard="⏱ Calculadora de horas", all="Todas las herramientas",
               hubTitle="Herramientas gratis para autónomos: factura, presupuesto y registro de horas | Go Charlie",
               hubDesc="Herramientas online gratuitas para autónomos y freelancers: factura, presupuesto y calculadora de horas en PDF. Sin registro.",
               hubH1="Herramientas gratis para autónomos", hubMeta="Sin registro • En el móvil y en el ordenador • Nada se guarda en un servidor",
               hubIntro="Pequeñas ayudas para el papeleo de cada trabajo. Gratis, sin cuenta y directamente en tu navegador.",
               invoiceD="Añade mano de obra, materiales e IVA y descarga la factura en PDF.",
               estimateD="Envía un presupuesto en PDF y, cuando el cliente acepte, conviértelo en factura con un clic.",
               timecardD="Suma las horas de la semana con descansos y horas extra y descarga el registro en PDF.",
               open="Abrir", moreH="", more="",
               appH="O deja que lo haga la app", app="Go Charlie, una app de control horario para trabajo en movilidad, registra por GPS las horas en cada obra, guarda los tickets con la obra y crea la factura con ellos."),
    "pl": dict(invoice="🧾 Faktura", estimate="📝 Wycena", timecard="⏱ Kalkulator godzin", all="Wszystkie narzędzia",
               hubTitle="Darmowe narzędzia dla pracujących w terenie: faktura, wycena i ewidencja godzin | Go Charlie",
               hubDesc="Darmowe narzędzia online dla jednoosobowych firm i freelancerów: faktura, wycena i kalkulator godzin pracy w PDF. Bez rejestracji.",
               hubH1="Darmowe narzędzia dla pracujących w terenie", hubMeta="Bez rejestracji • Na telefonie i komputerze • Nic nie trafia na serwer",
               hubIntro="Małe pomocniki do papierologii wokół zlecenia. Za darmo, bez konta, prosto w przeglądarce.",
               invoiceD="Wpisz robociznę, materiały i VAT i pobierz fakturę PDF.",
               estimateD="Wyślij wycenę w PDF, a po akceptacji zamień ją jednym kliknięciem na fakturę.",
               timecardD="Zsumuj godziny z tygodnia z przerwami i nadgodzinami i pobierz ewidencję w PDF.",
               open="Otwórz", moreH="Wolisz wersję do druku?",
               more='Darmowy <a href="/pl/szablony/ewidencja-godzin-pracy-wzor/">wzór ewidencji godzin pracy</a> pobierzesz jako Excel, który sam liczy godziny i kwotę, albo jako PDF do druku.',
               appH="Albo niech zrobi to aplikacja", app="Go Charlie, aplikacja dla pracujących w terenie, liczy godziny na każdym zleceniu przez GPS, przypisuje paragony do zlecenia i robi z nich fakturę."),
}

EST = {
    "en": dict(title="Free Estimate Generator for Contractors: Make a PDF Quote Online | Go Charlie",
               desc="Free online estimate and quote generator for contractors. List labor and materials, add tax and download a PDF estimate, then turn it into an invoice in one click. No sign-up.",
               h1="Free Estimate Generator",
               intro="Send a clean PDF estimate before the job: list the labor and materials, add tax and download. When the customer says yes, turn the same estimate into an invoice with one click. Free, no sign-up; everything stays in your browser.",
               num="Estimate #", due="Valid until", total="Estimate total",
               notes="Scope / terms", notesPh="What's included, what's not, start date, deposit and payment terms...",
               pdfBtn="⬇ Download PDF estimate", newBtn="New estimate", toInv="→ Turn into invoice",
               pdfTitle="ESTIMATE", file="Estimate",
               after1="Estimate downloaded. When the customer says yes, click \"Turn into invoice\".",
               tipsH="How to write an estimate that wins the job",
               tips=["Describe the scope in plain words: what you will do and with what materials.",
                     "Split labor and materials so the customer sees where the money goes.",
                     "Say what is not included (permits, haul-away, hidden damage) to avoid arguments later.",
                     "Give a validity date; material prices change.",
                     "Ask for a deposit on bigger jobs and write it in the terms."],
               extra="",
               faq=[("Is this estimate generator free?", "Yes. No sign-up and no e-mail. A small \"Created with Go Charlie\" line sits at the bottom of the PDF."),
                    ("What is the difference between an estimate and an invoice?", "An estimate is the expected price before the work; an invoice asks for payment after it. Make the estimate first and turn it into an invoice when the job is done, without typing everything again."),
                    ("Is my data sent anywhere?", "No. The PDF is made in your browser. Your business details are saved only in this browser.")]),
    "sk": dict(title="Cenová ponuka zdarma online: cenová ponuka v PDF pre živnostníkov | Go Charlie",
               desc="Bezplatný generátor cenových ponúk pre živnostníkov a freelancerov. Vyplňte prácu, materiál a DPH, stiahnite PDF ponuku a po dohode z nej spravte faktúru jedným klikom. Bez registrácie.",
               h1="Cenová ponuka zdarma",
               intro="Pošlite zákazníkovi prehľadnú cenovú ponuku v PDF ešte pred začatím práce: vyplňte prácu, materiál a DPH a stiahnite ju. Keď zákazník súhlasí, z tej istej ponuky spravíte faktúru jedným klikom. Zadarmo, bez registrácie; všetko zostáva vo vašom prehliadači.",
               num="Číslo ponuky", due="Platnosť do", total="Cena spolu",
               notes="Rozsah prác / podmienky", notesPh="Čo je v cene, čo nie je, termín začatia, záloha a platobné podmienky...",
               pdfBtn="⬇ Stiahnuť PDF ponuku", newBtn="Nová ponuka", toInv="→ Vytvoriť z ponuky faktúru",
               pdfTitle="CENOVÁ PONUKA", file="Cenova-ponuka",
               after1="Ponuka je stiahnutá. Keď zákazník súhlasí, kliknite na „Vytvoriť z ponuky faktúru“.",
               tipsH="Ako napísať cenovú ponuku, ktorá vyhrá zákazku",
               tips=["Popíšte rozsah prác jednoducho: čo urobíte a s akým materiálom.",
                     "Prácu a materiál dajte zvlášť, aby zákazník videl, kam idú peniaze.",
                     "Napíšte, čo v cene nie je (odvoz sutiny, povolenia, skryté vady), predídete sporom.",
                     "Uveďte platnosť ponuky, ceny materiálu sa menia.",
                     "Pri väčšej zákazke si pýtajte zálohu a napíšte ju do podmienok."],
               extra="",
               faq=[("Je generátor cenových ponúk zadarmo?", "Áno. Bez registrácie a bez e-mailu. Na spodku PDF je len malý riadok „Vytvorené v aplikácii Go Charlie“."),
                    ("Aký je rozdiel medzi cenovou ponukou a faktúrou?", "Ponuka je predpokladaná cena pred prácou, faktúra je výzva na zaplatenie po nej. Najprv pošlite ponuku a po dokončení z nej spravte faktúru bez opätovného písania."),
                    ("Posielajú sa moje údaje niekam?", "Nie. PDF vzniká vo vašom prehliadači a vaše údaje sa ukladajú iba v ňom.")]),
    "de": dict(title="Angebot kostenlos erstellen: Kostenvoranschlag als PDF für Dienstleister | Go Charlie",
               desc="Kostenloser Angebots- und Kostenvoranschlag-Generator für Dienstleister. Arbeit, Material und MwSt. eintragen, PDF herunterladen und nach der Zusage mit einem Klick in eine Rechnung verwandeln. Ohne Anmeldung.",
               h1="Angebot kostenlos erstellen",
               intro="Schicken Sie vor dem Auftrag ein sauberes Angebot als PDF: Arbeit, Material und MwSt. eintragen und herunterladen. Sagt der Kunde zu, wird aus demselben Angebot mit einem Klick die Rechnung. Kostenlos, ohne Anmeldung; alles bleibt in Ihrem Browser.",
               num="Angebotsnr.", due="Gültig bis", total="Angebotssumme",
               notes="Leistungsumfang / Bedingungen", notesPh="Was enthalten ist, was nicht, Starttermin, Anzahlung und Zahlungsbedingungen...",
               pdfBtn="⬇ PDF-Angebot herunterladen", newBtn="Neues Angebot", toInv="→ In Rechnung umwandeln",
               pdfTitle="ANGEBOT", file="Angebot",
               after1="Angebot heruntergeladen. Nach der Zusage auf „In Rechnung umwandeln“ klicken.",
               tipsH="So schreiben Sie ein Angebot, das den Auftrag bringt",
               tips=["Beschreiben Sie den Umfang klar: was Sie machen und mit welchem Material.",
                     "Arbeit und Material getrennt aufführen, damit der Kunde sieht, wofür er zahlt.",
                     "Nennen Sie, was nicht enthalten ist (Entsorgung, Genehmigungen, versteckte Schäden).",
                     "Geben Sie eine Gültigkeit an, Materialpreise ändern sich.",
                     "Bei größeren Aufträgen eine Anzahlung vereinbaren und in die Bedingungen schreiben."],
               extra="",
               faq=[("Ist der Angebotsgenerator kostenlos?", "Ja. Ohne Anmeldung und ohne E-Mail. Unten im PDF steht nur eine kleine Zeile „Erstellt mit Go Charlie“."),
                    ("Was ist der Unterschied zwischen Angebot und Rechnung?", "Das Angebot nennt den erwarteten Preis vor der Arbeit, die Rechnung fordert danach die Zahlung. Erst das Angebot schicken, nach dem Auftrag daraus die Rechnung machen, ohne alles neu zu tippen."),
                    ("Werden meine Daten irgendwohin gesendet?", "Nein. Das PDF entsteht in Ihrem Browser und Ihre Daten werden nur dort gespeichert.")]),
    "es": dict(title="Presupuesto gratis online: generador de presupuestos PDF para autónomos | Go Charlie",
               desc="Generador de presupuestos gratis para autónomos y freelancers. Añade mano de obra, materiales e IVA, descarga el PDF y conviértelo en factura con un clic. Sin registro.",
               h1="Presupuesto gratis",
               intro="Envía un presupuesto en PDF claro antes del trabajo: añade mano de obra, materiales e IVA y descárgalo. Cuando el cliente acepte, convierte el mismo presupuesto en factura con un clic. Gratis, sin registro; todo se queda en tu navegador.",
               num="N.º de presupuesto", due="Válido hasta", total="Total presupuesto",
               notes="Alcance / condiciones", notesPh="Qué incluye, qué no, fecha de inicio, anticipo y forma de pago...",
               pdfBtn="⬇ Descargar presupuesto PDF", newBtn="Nuevo presupuesto", toInv="→ Convertir en factura",
               pdfTitle="PRESUPUESTO", file="Presupuesto",
               after1="Presupuesto descargado. Cuando el cliente acepte, pulsa «Convertir en factura».",
               tipsH="Cómo hacer un presupuesto que consiga el trabajo",
               tips=["Describe el trabajo con palabras sencillas: qué harás y con qué materiales.",
                     "Separa mano de obra y materiales para que el cliente vea en qué paga.",
                     "Indica lo que no incluye (retirada de escombros, permisos, daños ocultos).",
                     "Pon una fecha de validez; los precios de los materiales cambian.",
                     "En trabajos grandes pide un anticipo y escríbelo en las condiciones."],
               extra="",
               faq=[("¿El generador de presupuestos es gratis?", "Sí. Sin registro y sin e-mail. Al pie del PDF solo aparece una pequeña línea «Creado con Go Charlie»."),
                    ("¿Qué diferencia hay entre presupuesto y factura?", "El presupuesto es el precio previsto antes del trabajo; la factura pide el pago después. Haz primero el presupuesto y conviértelo en factura al terminar, sin volver a escribirlo todo."),
                    ("¿Se envían mis datos a algún sitio?", "No. El PDF se crea en tu navegador y tus datos se guardan solo en él.")]),
    "pl": dict(title="Darmowa wycena online: wycena i oferta PDF dla pracujących w terenie | Go Charlie",
               desc="Darmowy generator wycen dla jednoosobowych firm i freelancerów. Wpisz robociznę, materiały i VAT, pobierz PDF i po akceptacji zamień wycenę na fakturę jednym kliknięciem. Bez rejestracji.",
               h1="Darmowa wycena",
               intro="Wyślij klientowi czytelną wycenę w PDF przed rozpoczęciem pracy: wpisz robociznę, materiały i VAT i pobierz ją. Gdy klient się zgodzi, zamienisz tę samą wycenę na fakturę jednym kliknięciem. Za darmo, bez rejestracji; wszystko zostaje w przeglądarce.",
               num="Nr wyceny", due="Ważna do", total="Razem",
               notes="Zakres prac / warunki", notesPh="Co jest w cenie, czego nie ma, termin rozpoczęcia, zaliczka i warunki płatności...",
               pdfBtn="⬇ Pobierz wycenę PDF", newBtn="Nowa wycena", toInv="→ Zamień na fakturę",
               pdfTitle="WYCENA", file="Wycena",
               after1="Wycena pobrana. Gdy klient się zgodzi, kliknij „Zamień na fakturę”.",
               tipsH="Jak napisać wycenę, która wygra zlecenie",
               tips=["Opisz zakres prostymi słowami: co zrobisz i z jakich materiałów.",
                     "Robociznę i materiały wpisz osobno, żeby klient widział, za co płaci.",
                     "Napisz, czego nie ma w cenie (wywóz gruzu, pozwolenia, ukryte usterki).",
                     "Podaj termin ważności, ceny materiałów się zmieniają.",
                     "Przy większym zleceniu poproś o zaliczkę i wpisz ją w warunki."],
               extra="",
               faq=[("Czy generator wycen jest darmowy?", "Tak. Bez rejestracji i bez e-maila. Na dole PDF jest tylko mała linijka „Utworzono w Go Charlie”."),
                    ("Czym różni się wycena od faktury?", "Wycena to przewidywana cena przed pracą, faktura to wezwanie do zapłaty po niej. Najpierw wyślij wycenę, a po zakończeniu zamień ją na fakturę bez ponownego wpisywania."),
                    ("Czy moje dane są gdzieś wysyłane?", "Nie. PDF powstaje w przeglądarce i tylko tam są zapisywane Twoje dane.")]),
}

TC = {
    "en": dict(title="Free Time Card Calculator with Breaks and Overtime: Weekly Hours to PDF | Go Charlie",
               desc="Free time card calculator: enter start and end times and breaks for each day, get total hours, overtime and pay for the week, and download a PDF time card. No sign-up.",
               h1="Free Time Card Calculator",
               intro="Enter when you started and finished each day and how long the break was. The calculator adds up the week, splits regular hours and overtime, works out the pay and gives you a PDF time card to send or keep.",
               name="Name", namePh="Your name or employee name", week="Week starting", rate="Hourly rate", otAfter="Overtime after (hours/week)", otX="Overtime rate ×",
               day="Day", start="Start", end="End", brk="Break (min)", hours="Hours",
               copy="Copy first day to weekdays", clear="Clear week",
               total="Total hours", regular="Regular", overtime="Overtime", pay="Total pay", decimal="decimal",
               pdfBtn="⬇ Download PDF time card", pdfTitle="TIME CARD", file="Time-card", weekOf="Week",
               after1="Time card downloaded. Tired of writing down hours?",
               after2="Go Charlie, an app for people who work on the go, starts the timer when you arrive at a job and stops it when you leave, by GPS. The week adds up by itself.",
               tipsH="How to fill in a time card",
               tips=["Write the times the same day, not on Friday from memory; the hours you forget are money you lose.",
                     "Unpaid lunch goes in the break column; short paid breaks do not.",
                     "A shift past midnight is fine: enter the end time and the calculator counts into the next day.",
                     "In most US states overtime is paid after 40 hours a week at 1.5 × the rate; check your state's rules.",
                     "Hours in decimal (7.75) are what you multiply by the rate; 7:45 means 7 hours 45 minutes."],
               appH="Hours without writing: the Go Charlie app",
               app="Save each job address once. The timer starts when you arrive and stops when you leave, the hours go on the right job, and at the end of the week you have the hours and the invoice ready.",
               faq=[("How do I convert minutes to decimal hours?", "Divide the minutes by 60: 15 minutes = 0.25, 30 = 0.5, 45 = 0.75. The calculator shows both 7:45 and 7.75."),
                    ("Does the calculator handle overnight shifts?", "Yes. If the end time is earlier than the start, it counts into the next day."),
                    ("Is my data sent anywhere?", "No. Everything is calculated in your browser and the week is remembered only on this device.")]),
    "sk": dict(title="Kalkulačka odpracovaných hodín zdarma: výkaz hodín za týždeň v PDF | Go Charlie",
               desc="Bezplatná kalkulačka odpracovaných hodín: zadajte príchod, odchod a prestávku pre každý deň, získajte súčet hodín, nadčasy a zárobok za týždeň a stiahnite výkaz v PDF. Bez registrácie.",
               h1="Kalkulačka odpracovaných hodín",
               intro="Zadajte, kedy ste každý deň začali a skončili a aká dlhá bola prestávka. Kalkulačka sčíta týždeň, oddelí nadčasy, vypočíta zárobok a pripraví výkaz hodín v PDF na odoslanie alebo do archívu.",
               name="Meno", namePh="Vaše meno alebo meno pracovníka", week="Týždeň od", rate="Hodinová sadzba", otAfter="Nadčas po (hod./týždeň)", otX="Príplatok za nadčas ×",
               day="Deň", start="Od", end="Do", brk="Prestávka (min)", hours="Hodiny",
               copy="Skopírovať prvý deň na pracovné dni", clear="Vymazať týždeň",
               total="Spolu hodín", regular="Bežné", overtime="Nadčas", pay="Zárobok spolu", decimal="desatinne",
               pdfBtn="⬇ Stiahnuť výkaz v PDF", pdfTitle="VÝKAZ HODÍN", file="Vykaz-hodin", weekOf="Týždeň",
               after1="Výkaz je stiahnutý. Nebaví vás zapisovať hodiny?",
               after2="Go Charlie je aplikácia pre prácu v teréne aj u klientov: časovač spustí, keď prídete na zákazku, a zastaví, keď odídete, cez GPS. Týždeň sa sčíta sám.",
               tipsH="Ako vyplniť výkaz hodín",
               tips=["Časy zapisujte v ten istý deň, nie v piatok spamäti; zabudnuté hodiny sú stratené peniaze.",
                     "Neplatenú obedňajšiu prestávku zapíšte do stĺpca prestávka.",
                     "Zmena cez polnoc nevadí: zadajte čas konca a kalkulačka počíta do ďalšieho dňa.",
                     "Nadčasy nechajte prázdne, ak ich neúčtujete; inak zadajte, od koľkých hodín týždenne platia.",
                     "Desatinné hodiny (7,75) sa násobia sadzbou; 7:45 znamená 7 hodín 45 minút."],
               appH="Hodiny bez zapisovania: aplikácia Go Charlie",
               app="Adresu zákazky uložíte raz. Časovač sa spustí, keď prídete, a zastaví, keď odídete; hodiny idú na správnu zákazku a na konci týždňa máte hodiny aj faktúru hotové.",
               faq=[("Ako prepočítam minúty na desatinné hodiny?", "Minúty vydeľte 60: 15 minút = 0,25, 30 = 0,5, 45 = 0,75. Kalkulačka ukazuje oboje, 7:45 aj 7,75."),
                    ("Zvláda kalkulačka nočné zmeny?", "Áno. Ak je koniec skôr ako začiatok, počíta sa do ďalšieho dňa."),
                    ("Posielajú sa moje údaje niekam?", "Nie. Všetko sa počíta vo vašom prehliadači a týždeň si pamätá iba toto zariadenie.")]),
    "de": dict(title="Stundenrechner kostenlos: Arbeitszeit mit Pausen und Überstunden als PDF-Stundenzettel | Go Charlie",
               desc="Kostenloser Arbeitszeitrechner: Beginn, Ende und Pause pro Tag eingeben, Wochenstunden, Überstunden und Lohn erhalten und den Stundenzettel als PDF herunterladen. Ohne Anmeldung.",
               h1="Stundenrechner: Arbeitszeit berechnen",
               intro="Tragen Sie für jeden Tag Beginn, Ende und Pause ein. Der Rechner zählt die Woche zusammen, trennt Überstunden, berechnet den Lohn und erstellt einen Stundenzettel als PDF.",
               name="Name", namePh="Ihr Name oder Name des Mitarbeiters", week="Woche ab", rate="Stundensatz", otAfter="Überstunden ab (Std./Woche)", otX="Überstundenfaktor ×",
               day="Tag", start="Beginn", end="Ende", brk="Pause (Min.)", hours="Stunden",
               copy="Ersten Tag auf Werktage kopieren", clear="Woche leeren",
               total="Stunden gesamt", regular="Normal", overtime="Überstunden", pay="Lohn gesamt", decimal="dezimal",
               pdfBtn="⬇ Stundenzettel als PDF", pdfTitle="STUNDENZETTEL", file="Stundenzettel", weekOf="Woche",
               after1="Stundenzettel heruntergeladen. Keine Lust mehr, Stunden aufzuschreiben?",
               after2="Go Charlie, eine App für die mobile Zeiterfassung, startet die Zeit bei Ankunft auf der Baustelle und stoppt sie beim Gehen, per GPS. Die Woche rechnet sich selbst zusammen.",
               tipsH="So füllen Sie einen Stundenzettel aus",
               tips=["Zeiten am selben Tag eintragen, nicht freitags aus dem Gedächtnis; vergessene Stunden sind verlorenes Geld.",
                     "Unbezahlte Mittagspause in die Spalte Pause.",
                     "Schicht über Mitternacht ist kein Problem: Ende eintragen, der Rechner zählt in den nächsten Tag.",
                     "Überstunden leer lassen, wenn Sie keine abrechnen; sonst eintragen, ab wie vielen Wochenstunden sie gelten.",
                     "Dezimalstunden (7,75) werden mit dem Satz multipliziert; 7:45 heißt 7 Stunden 45 Minuten."],
               appH="Stunden ohne Aufschreiben: die App Go Charlie",
               app="Speichern Sie jede Baustellenadresse einmal. Die Zeit startet bei Ankunft und stoppt beim Gehen; die Stunden landen beim richtigen Auftrag, und am Wochenende sind Stunden und Rechnung fertig.",
               faq=[("Wie rechne ich Minuten in Dezimalstunden um?", "Minuten durch 60 teilen: 15 Minuten = 0,25, 30 = 0,5, 45 = 0,75. Der Rechner zeigt beides, 7:45 und 7,75."),
                    ("Kann der Rechner Nachtschichten?", "Ja. Liegt das Ende vor dem Beginn, wird in den nächsten Tag gezählt."),
                    ("Werden meine Daten gesendet?", "Nein. Alles wird in Ihrem Browser berechnet und die Woche nur auf diesem Gerät gespeichert.")]),
    "es": dict(title="Calculadora de horas trabajadas gratis: registro semanal con descansos y horas extra en PDF | Go Charlie",
               desc="Calculadora de horas trabajadas gratis: introduce entrada, salida y descanso de cada día, obtén el total de horas, horas extra y el importe de la semana y descarga el registro en PDF. Sin registro.",
               h1="Calculadora de horas trabajadas",
               intro="Introduce a qué hora empezaste y terminaste cada día y cuánto duró el descanso. La calculadora suma la semana, separa las horas extra, calcula el importe y te da un registro de horas en PDF.",
               name="Nombre", namePh="Tu nombre o el del trabajador", week="Semana desde", rate="Precio por hora", otAfter="Horas extra a partir de (h/semana)", otX="Recargo horas extra ×",
               day="Día", start="Entrada", end="Salida", brk="Descanso (min)", hours="Horas",
               copy="Copiar el primer día a los laborables", clear="Borrar semana",
               total="Total de horas", regular="Normales", overtime="Extra", pay="Importe total", decimal="decimal",
               pdfBtn="⬇ Descargar registro PDF", pdfTitle="REGISTRO DE HORAS", file="Registro-horas", weekOf="Semana",
               after1="Registro descargado. ¿Cansado de apuntar horas?",
               after2="Go Charlie, una app de control horario para trabajo en movilidad, inicia el contador al llegar a la obra y lo para al salir, por GPS. La semana se suma sola.",
               tipsH="Cómo rellenar un registro de horas",
               tips=["Apunta las horas el mismo día, no el viernes de memoria; las horas olvidadas son dinero perdido.",
                     "La comida no pagada va en la columna de descanso.",
                     "Un turno que pasa de medianoche no es problema: pon la hora de salida y se cuenta en el día siguiente.",
                     "Deja las horas extra vacías si no las cobras; si no, indica a partir de cuántas horas semanales cuentan.",
                     "Las horas en decimal (7,75) son las que se multiplican por la tarifa; 7:45 son 7 horas y 45 minutos."],
               appH="Horas sin apuntar: la app Go Charlie",
               app="Guarda la dirección de cada obra una vez. El contador arranca al llegar y se para al irte; las horas van a la obra correcta y al final de la semana tienes las horas y la factura listas.",
               faq=[("¿Cómo paso minutos a horas decimales?", "Divide los minutos entre 60: 15 minutos = 0,25, 30 = 0,5, 45 = 0,75. La calculadora muestra ambos, 7:45 y 7,75."),
                    ("¿Sirve para turnos de noche?", "Sí. Si la salida es anterior a la entrada, se cuenta en el día siguiente."),
                    ("¿Se envían mis datos?", "No. Todo se calcula en tu navegador y la semana se guarda solo en este dispositivo.")]),
    "pl": dict(title="Kalkulator godzin pracy za darmo: ewidencja tygodniowa z przerwami i nadgodzinami w PDF | Go Charlie",
               desc="Darmowy kalkulator godzin pracy: wpisz początek, koniec i przerwę dla każdego dnia, otrzymaj sumę godzin, nadgodziny i zarobek za tydzień i pobierz ewidencję w PDF. Bez rejestracji.",
               h1="Kalkulator godzin pracy",
               intro="Wpisz, o której każdego dnia zacząłeś i skończyłeś oraz ile trwała przerwa. Kalkulator zsumuje tydzień, oddzieli nadgodziny, policzy zarobek i przygotuje ewidencję godzin w PDF.",
               name="Imię i nazwisko", namePh="Twoje imię lub pracownika", week="Tydzień od", rate="Stawka godzinowa", otAfter="Nadgodziny po (godz./tydzień)", otX="Dodatek za nadgodziny ×",
               day="Dzień", start="Od", end="Do", brk="Przerwa (min)", hours="Godziny",
               copy="Skopiuj pierwszy dzień na dni robocze", clear="Wyczyść tydzień",
               total="Razem godzin", regular="Zwykłe", overtime="Nadgodziny", pay="Zarobek razem", decimal="dziesiętnie",
               pdfBtn="⬇ Pobierz ewidencję PDF", pdfTitle="EWIDENCJA GODZIN", file="Ewidencja-godzin", weekOf="Tydzień",
               after1="Ewidencja pobrana. Masz dość zapisywania godzin?",
               after2="Go Charlie, aplikacja dla pracujących w terenie, włącza licznik, gdy przyjeżdżasz na zlecenie, i wyłącza, gdy odjeżdżasz, przez GPS. Tydzień sumuje się sam.",
               tipsH="Jak wypełnić ewidencję godzin",
               tips=["Zapisuj godziny tego samego dnia, nie w piątek z pamięci; zapomniane godziny to stracone pieniądze.",
                     "Nieopłaconą przerwę obiadową wpisz w kolumnę przerwa.",
                     "Zmiana po północy to nie problem: wpisz godzinę końca, a kalkulator liczy do następnego dnia.",
                     "Zostaw nadgodziny puste, jeśli ich nie rozliczasz; w przeciwnym razie wpisz, od ilu godzin tygodniowo obowiązują.",
                     "Godziny dziesiętne (7,75) mnoży się przez stawkę; 7:45 to 7 godzin i 45 minut."],
               appH="Godziny bez zapisywania: aplikacja Go Charlie",
               app="Adres każdego zlecenia zapisujesz raz. Licznik startuje, gdy przyjeżdżasz, i zatrzymuje się, gdy wyjeżdżasz; godziny trafiają do właściwego zlecenia, a na koniec tygodnia masz gotowe godziny i fakturę.",
               faq=[("Jak przeliczyć minuty na godziny dziesiętne?", "Podziel minuty przez 60: 15 minut = 0,25, 30 = 0,5, 45 = 0,75. Kalkulator pokazuje oba zapisy, 7:45 i 7,75."),
                    ("Czy kalkulator obsługuje zmiany nocne?", "Tak. Jeśli koniec jest wcześniej niż początek, liczy do następnego dnia."),
                    ("Czy moje dane są gdzieś wysyłane?", "Nie. Wszystko liczy się w przeglądarce, a tydzień jest zapamiętany tylko na tym urządzeniu.")]),
}

TCJS = r"""
  (function(){
    const C=__CFG__, L=C.L, f=document.getElementById('tc'), E=f.elements, body=document.getElementById('days'), LS='bx_timecard_v1';
    const pad=n=>String(n).padStart(2,'0');
    const iso=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
    const dec=(n,dp)=>n.toLocaleString(C.locale,{minimumFractionDigits:dp,maximumFractionDigits:dp});
    const num=v=>{const x=parseFloat(String(v).replace(/\s/g,'').replace(',','.'));return isFinite(x)?x:0};
    const money=n=>{try{return new Intl.NumberFormat(C.locale,{style:'currency',currency:C.cur}).format(Math.round(n*100)/100)}catch(e){return dec(n,2)}};
    const hm=m=>Math.floor(m/60)+':'+pad(Math.round(m%60));
    const tmin=v=>{if(!v)return null;const [h,m]=v.split(':').map(Number);return h*60+m};
    function weekStart(d){const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());const back=(x.getDay()-C.firstDay+7)%7;x.setDate(x.getDate()-back);return x}
    function days(){const s=E.week.value?new Date(E.week.value+'T12:00:00'):weekStart(new Date());return [...Array(7)].map((_,i)=>{const d=new Date(s);d.setDate(s.getDate()+i);return d})}
    const dlabel=d=>d.toLocaleDateString(C.locale,{weekday:'short'}), dshort=d=>d.toLocaleDateString(C.locale,{day:'numeric',month:'numeric'});
    function build(saved){
      body.innerHTML='';
      days().forEach((d,i)=>{const tr=document.createElement('tr'); const s=(saved&&saved[i])||{};
        tr.innerHTML='<td class="tc-d"><b></b> <span></span></td><td><input type="time" class="s"></td><td><input type="time" class="e"></td><td><input class="b" inputmode="numeric"></td><td class="tc-h">0:00</td>';
        tr.querySelector('b').textContent=dlabel(d); tr.querySelector('span').textContent=dshort(d);
        tr.querySelector('.s').value=s.s||''; tr.querySelector('.e').value=s.e||''; tr.querySelector('.b').value=s.b||'';
        body.appendChild(tr)});
    }
    function rowsData(){return [...body.querySelectorAll('tr')].map(tr=>({s:tr.querySelector('.s').value,e:tr.querySelector('.e').value,b:tr.querySelector('.b').value}))}
    function mins(r){const a=tmin(r.s),b=tmin(r.e); if(a==null||b==null)return 0; let m=b-a; if(m<0)m+=1440; return Math.max(0,m-num(r.b))}
    function calc(){
      const rs=rowsData(); let tot=0;
      [...body.querySelectorAll('tr')].forEach((tr,i)=>{const m=mins(rs[i]); tot+=m; tr.querySelector('.tc-h').textContent=m?hm(m):'–'});
      const ot=E.ot.value===''?Infinity:num(E.ot.value)*60, reg=Math.min(tot,ot), over=Math.max(0,tot-ot), rate=num(E.rate.value), x=num(E.otx.value)||1;
      const pay=reg/60*rate+over/60*rate*x;
      document.getElementById('tTot').textContent=hm(tot)+'  ('+dec(tot/60,2)+' h)';
      document.getElementById('tReg').textContent=hm(reg)+'  ('+dec(reg/60,2)+' h)';
      document.getElementById('tOt').textContent=hm(over)+'  ('+dec(over/60,2)+' h)';
      document.getElementById('tPay').textContent=rate?money(pay):'–';
      try{localStorage.setItem(LS,JSON.stringify({name:E.name.value,rate:E.rate.value,ot:E.ot.value,otx:E.otx.value,week:E.week.value,rows:rs}))}catch(e){}
      return {tot,reg,over,rate,x,pay,rs};
    }
    let st={}; try{st=JSON.parse(localStorage.getItem(LS)||'{}')}catch(e){}
    E.name.value=st.name||''; E.rate.value=st.rate||''; E.ot.value=st.ot!=null?st.ot:C.otDefault; E.otx.value=st.otx||'1.5';
    E.week.value=st.week||iso(weekStart(new Date()));
    build(st.week===E.week.value?st.rows:null); calc();
    f.addEventListener('input',calc);
    E.week.addEventListener('change',()=>{build(rowsData());calc()});
    document.getElementById('copy').onclick=()=>{const t=[...body.querySelectorAll('tr')], si=Math.max(0,t.findIndex(r=>r.querySelector('.s').value)), src=t[si]; t.forEach((tr,i)=>{const d=days()[i].getDay(); if(i!==si&&d!==0&&d!==6)['.s','.e','.b'].forEach(c=>tr.querySelector(c).value=src.querySelector(c).value)}); calc()};
    document.getElementById('clear').onclick=()=>{body.querySelectorAll('input').forEach(i=>i.value=''); calc()};
    document.getElementById('pdf').onclick=function(){
      if(!window.jspdf||!window.BX_ROBOTO){alert(L.loading);return}
      const r=calc(), ds=days(), {jsPDF}=window.jspdf, doc=new jsPDF({unit:'pt',format:C.paper}), W=doc.internal.pageSize.getWidth(), H=doc.internal.pageSize.getHeight(), M=48;
      doc.addFileToVFS('Roboto.ttf',window.BX_ROBOTO); doc.addFont('Roboto.ttf','Roboto','normal'); doc.setFont('Roboto','normal');
      const G=[61,100,45], grey=[107,114,128], ink=[17,24,39]; let bold=false;
      const col=c=>{doc.setTextColor(...c);doc.setDrawColor(...c)}, T=(s,x,y,o)=>{o=Object.assign({},o||{}); if(bold){o.renderingMode='fillThenStroke';doc.setLineWidth(0.35)} doc.text(s,x,y,o)};
      const fd=d=>d.toLocaleDateString(C.locale,{day:'numeric',month:'numeric',year:'numeric'});
      col(G); bold=true; doc.setFontSize(24); T(L.pdfTitle,M,66);
      bold=false; col(ink); doc.setFontSize(11); T(E.name.value||'',M,90);
      col(grey); doc.setFontSize(9.5); T(L.weekOf+': '+fd(ds[0])+' – '+fd(ds[6]),M,106);
      let y=130; const cx=[M,M+150,M+235,M+320,W-M];
      doc.setFillColor(...G); doc.rect(M,y,W-2*M,20,'F'); col([255,255,255]); bold=true; doc.setFontSize(9);
      T(L.day,cx[0]+6,y+13); T(L.start,cx[1]+6,y+13); T(L.end,cx[2]+6,y+13); T(L.brk,cx[3]+6,y+13); T(L.hours,cx[4]-6,y+13,{align:'right'});
      y+=20; bold=false; doc.setFontSize(10);
      ds.forEach((d,i)=>{const rw=r.rs[i], m=mins(rw); col(ink);
        T(dlabel(d)+'  '+fd(d),cx[0]+6,y+14); T(rw.s||'',cx[1]+6,y+14); T(rw.e||'',cx[2]+6,y+14); T(rw.b?String(rw.b):'',cx[3]+6,y+14); T(m?hm(m)+'  ('+dec(m/60,2)+')':'–',cx[4]-6,y+14,{align:'right'});
        y+=22; doc.setDrawColor(215,215,215); doc.setLineWidth(0.5); doc.line(M,y,W-M,y)});
      y+=22; col(ink); doc.setFontSize(10);
      const line=(a,b)=>{T(a,W-260,y);T(b,W-M,y,{align:'right'});y+=16};
      line(L.regular, hm(r.reg)+'  ('+dec(r.reg/60,2)+' h)'); if(r.over>0)line(L.overtime, hm(r.over)+'  ('+dec(r.over/60,2)+' h)');
      bold=true; col(G); doc.setFontSize(12); line(L.total, hm(r.tot)+'  ('+dec(r.tot/60,2)+' h)');
      if(r.rate){bold=false; col(ink); doc.setFontSize(10); line(L.rate, money(r.rate)+(r.over>0?'  (× '+dec(r.x,1)+')':'')); bold=true; col(G); doc.setFontSize(12); line(L.pay, money(r.pay).replace(/[  ]/g,' '))}
      bold=false; y+=40; col(grey); doc.setFontSize(9); doc.setDrawColor(150,150,150); doc.line(M,y,M+180,y); doc.line(W-M-180,y,W-M,y);
      T(L.sign1,M,y+12); T(L.sign2,W-M-180,y+12);
      doc.setFontSize(7.5); doc.textWithLink(L.created,M,H-22,{url:'https://www.gocharlieapp.com'+C.home+'?utm_source=timecard_calculator&utm_medium=pdf&utm_campaign=created_with'});
      doc.save(L.file+'-'+iso(ds[0])+'.pdf');
      const a=document.getElementById('after'); a.style.display='flex'; a.scrollIntoView({behavior:'smooth',block:'center'});
      if(window.bxCount)window.bxCount({event:'tool_pdf',source:'timecard_calculator',medium:'web',campaign:C.lang});
    };
  })();
"""

SIGN = {"en": ("Signature", "Approved by"), "sk": ("Podpis", "Schválil"), "de": ("Unterschrift", "Genehmigt von"),
        "es": ("Firma", "Aprobado por"), "pl": ("Podpis", "Zatwierdził")}
OT_DEFAULT = {"en": "40", "sk": "", "de": "", "es": "", "pl": ""}


def tool_path(lang, rel):
    return f"/{rel}" if lang == "en" else f"/{lang}/{rel}"


def badges():
    return """      <div style="display:flex;gap:16px;justify-content:center;align-items:center;flex-wrap:wrap;">
        <a href="https://apps.apple.com/us/app/id6757809629" target="_blank" rel="noopener noreferrer"><img src="https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/en-us?size=250x83&amp;releaseDate=1711929600" alt="Download on the App Store" style="height:44px;border-radius:6px;transform:translateY(2px);"></a>
        <a href="https://play.google.com/store/apps/details?id=com.tomakles.baxilancer" target="_blank" style="display:flex;align-items:center;" title="Get it on Google Play"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Google Play" style="height:64px;"></a>
      </div>"""


def tabs(lang, active):
    tb = TABS[lang]
    links = [(k, tool_path(lang, rel), tb[k]) for k, rel in TOOLS] + [("hub", tool_path(lang, "tools/"), tb["all"])]
    return '<nav class="tool-tabs" aria-label="tools">' + "".join(
        f'<a href="{href}"{" class=\"on\" aria-current=\"page\"" if k == active else ""}>{e(lbl)}</a>' for k, href, lbl in links) + "</nav>"


SHELL_CSS = """  <style>
    .tool-tabs{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
    .tool-tabs a{padding:8px 14px;border-radius:999px;border:1px solid var(--border-grey);background:#fff;color:var(--text-main);text-decoration:none;font-weight:700;font-size:14px}
    .tool-tabs a:hover{border-color:var(--primary-green);color:var(--primary-green)}
    .tool-tabs a.on{background:var(--primary-green);border-color:var(--primary-green);color:#fff}
  </style>
"""


def shell(lang, rel, title, desc, h1, meta, body, lds, active):
    t = T[lang]
    url = SITE + tool_path(lang, rel)
    h = home(lang)
    alts = "\n".join(f'  <link rel="alternate" href="{SITE}{tool_path(l, rel)}" hreflang="{l}" />' for l in LANGS)
    alts += f'\n  <link rel="alternate" href="{SITE}{tool_path("en", rel)}" hreflang="x-default" />'
    ld = "\n".join(f'  <script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n  </script>' for x in lds)
    nav = "\n".join(f'        <a href="{h}{p}">{e(n)}</a>' for p, n in t["nav"])
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script src="/assets/lang.js" defer></script>
  <link rel="stylesheet" href="/assets/footer.css" />
  <script src="/assets/footer.js?v=tools1" defer></script>

  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1" />
  <link rel="canonical" href="{url}" />

{alts}

  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" href="/favicon.png" />
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <meta name="theme-color" content="#11244b" />

  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Go Charlie" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}/logo.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(title)}" />
  <meta name="twitter:description" content="{e(desc)}" />
  <meta name="twitter:image" content="{SITE}/logo.png" />

{ld}

{CSS}{SHELL_CSS}  <link rel="stylesheet" href="/assets/modern.css?v=2" />
  <script src="/assets/modern.js?v=4" defer></script>
</head>
<body>

<header>
  <div class="header-inner">
    <div class="top">
      <a class="brand" href="{h}">
        <img src="/favicon-192x192.png" alt="Go Charlie logo" class="logo-icon" width="72" height="72">
        <div class="logo-text"><span>GO</span> CHARLIE</div>
      </a>

      <div class="nav">
{nav}
      </div>
    </div>

    <div class="title">
      <h1>{e(h1)}</h1>
      <div class="meta">{e(meta)}</div>
      {tabs(lang, active)}
    </div>
  </div>
</header>

<main>
{body}
</main>

<footer>
  © 2026 Go Charlie • {t['footer']}
</footer>

</body>
</html>
"""


def ld_page(lang, rel, h1, app=None):
    x = {"@context": "https://schema.org", "@type": "WebApplication" if app else "WebPage", "name": h1, "inLanguage": T[lang]["html_lang"],
         "url": SITE + tool_path(lang, rel), "datePublished": DATE, "dateModified": DATE,
         "publisher": {"@type": "Organization", "name": "Go Charlie", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}}}
    if app:
        x.update({"applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)",
                  "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": T[lang]["cur"]}})
    return x


def ld_faq(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def doc_body(lang, kind):
    """Invoice or estimate form; the estimate overrides some invoice texts."""
    t = dict(T[lang]); 
    if kind == "estimate":
        t.update(EST[lang])
    h = home(lang)
    opts = "".join(f'<option{" selected" if c == t["cur"] else ""}>{c}</option>' for c in CURRENCIES)
    cfg = dict(lang=lang, kind=kind, locale=t["locale"], cur=t["cur"], paper=t["paper"], datefmt=t["datefmt"], home=h,
               numPrefix="E-" if kind == "estimate" else "", invoiceUrl=tool_path(lang, "tools/invoice-generator/"),
               L={k: t[k] for k in ["itemPh", "row1", "row2", "remove", "loading", "pdfTitle", "yourBiz", "billTo", "site",
                                    "created", "file", "num", "date", "due", "cDesc", "cQty", "cRate", "cAmt", "sub", "tax", "total"]})
    js = JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/"))
    tips = "\n".join(f"      <li>{e(x)}</li>" for x in t["tips"])
    faq = "\n".join(f"    <h3>{e(q)}</h3>\n    <p>{e(a)}</p>" for q, a in t["faq"])
    extra = f"\n    <p>{t['extra']}</p>\n" if t["extra"] else ""
    toinv = f'\n        <button type="button" id="toinv" class="ig-btn ig-light">{e(t["toInv"])}</button>' if kind == "estimate" else ""
    return f"""  <article>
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
        <button type="button" id="pdf" class="ig-btn">{e(t['pdfBtn'])}</button>{toinv}
        <button type="button" id="clear" class="ig-btn ig-light">{e(t['newBtn'])}</button>
      </div>
    </form>

    <div id="after" class="callout" style="display:none;flex-direction:column;align-items:center;gap:12px;text-align:center;">
      <p style="margin:0;font-weight:bold;">{e(t['after1'])}</p>
      <p style="margin:0;">{e(t['after2'])}</p>
{badges()}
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

{DOC_CSS}
  <script src="/assets/vendor/jspdf-4.2.1.umd.min.js" defer></script>
  <script src="/assets/vendor/roboto-latin-ext.js" defer></script>
  <script>{js}  </script>""", t


DOC_CSS = """  <style>
    .ig fieldset{border:1px solid var(--border-grey);border-radius:12px;padding:12px;margin:0;display:flex;flex-direction:column;gap:8px}
    .ig legend{font-weight:700;color:var(--primary-green-dark);padding:0 4px}
    .ig input,.ig textarea,.ig select{font:inherit;padding:8px 10px;border:1px solid var(--border-grey);border-radius:8px;width:100%;background:#fff}
    .ig-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
    .ig-row4{display:grid;grid-template-columns:repeat(3,1fr) 110px;gap:12px;margin-bottom:14px}
    .ig-row4 label,.ig-block{display:flex;flex-direction:column;gap:4px;font-size:13px;font-weight:600;color:var(--text-muted)}
    .ig-block{margin:14px 0}
    .ig-items{width:100%;border-collapse:collapse;margin-bottom:8px}
    .ig-items th{background:var(--primary-green);color:#fff;font-size:13px;text-align:left;padding:8px}
    .ig-items td{padding:4px;border-bottom:1px solid var(--border-grey)}
    .ig-items td:nth-child(2),.ig-items td:nth-child(3){width:110px}
    .ig-items td:nth-child(4){width:120px;text-align:right;font-weight:600}
    .ig-items td:nth-child(5){width:36px}
    .ig-del{border:0;background:none;font-size:18px;cursor:pointer;color:#9ca3af}
    .ig-totals{margin-left:auto;max-width:340px;display:flex;flex-direction:column;gap:6px;margin-top:10px}
    .ig-totals div{display:flex;justify-content:space-between;align-items:center;gap:8px}
    .ig-total{font-size:18px;color:var(--primary-green-dark);border-top:2px solid var(--primary-green);padding-top:6px}
    .ig-btn{font:inherit;font-weight:700;padding:12px 18px;border-radius:999px;border:0;background:var(--primary-green);color:#fff;cursor:pointer}
    .ig-light{background:#fff;color:var(--primary-green);border:1px solid var(--border-grey);padding:8px 14px}
    .ig-actions{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
    @media (max-width:640px){.ig-grid{grid-template-columns:1fr}.ig-row4{grid-template-columns:1fr 1fr}.ig-items td:nth-child(2),.ig-items td:nth-child(3),.ig-items td:nth-child(4){width:70px}}
  </style>"""


def doc_page(lang, kind):
    rel = dict(TOOLS)[kind]
    body, t = doc_body(lang, kind)
    meta = T[lang]["meta"]
    return shell(lang, rel, t["title"], t["desc"], t["h1"], meta, body,
                 [ld_page(lang, rel, t["h1"], app=True), ld_faq(t["faq"])], kind)


def timecard_page(lang):
    rel = dict(TOOLS)["timecard"]
    t = TC[lang]; base = T[lang]
    L = {k: t[k] for k in ["pdfTitle", "file", "weekOf", "day", "start", "end", "brk", "hours", "regular", "overtime", "total", "rate", "pay"]}
    L.update(loading=base["loading"], created=base["created"], sign1=SIGN[lang][0], sign2=SIGN[lang][1])
    cfg = dict(lang=lang, locale=base["locale"], cur=base["cur"], paper=base["paper"], home=home(lang),
               firstDay=0 if lang == "en" else 1, otDefault=OT_DEFAULT[lang], L=L)
    js = TCJS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/"))
    tips = "\n".join(f"      <li>{e(x)}</li>" for x in t["tips"])
    faq = "\n".join(f"    <h3>{e(q)}</h3>\n    <p>{e(a)}</p>" for q, a in t["faq"])
    body = f"""  <article>
    <p>
      {e(t['intro'])}
    </p>

    <form id="tc" class="ig" autocomplete="on" onsubmit="return false">
      <div class="tc-top">
        <label>{e(t['name'])}<input name="name" placeholder="{e(t['namePh'])}" /></label>
        <label>{e(t['week'])}<input name="week" type="date" /></label>
      </div>
      <div class="tc-scroll">
      <table class="ig-items tc-table">
        <thead><tr><th>{e(t['day'])}</th><th>{e(t['start'])}</th><th>{e(t['end'])}</th><th>{e(t['brk'])}</th><th>{e(t['hours'])}</th></tr></thead>
        <tbody id="days"></tbody>
      </table>
      </div>
      <div class="ig-actions" style="margin:8px 0 14px">
        <button type="button" id="copy" class="ig-btn ig-light">{e(t['copy'])}</button>
        <button type="button" id="clear" class="ig-btn ig-light">{e(t['clear'])}</button>
      </div>
      <div class="tc-top tc-pay">
        <label>{e(t['rate'])} ({base['cur']})<input name="rate" inputmode="decimal" /></label>
        <label>{e(t['otAfter'])}<input name="ot" inputmode="decimal" placeholder="–" /></label>
        <label>{e(t['otX'])}<input name="otx" inputmode="decimal" /></label>
      </div>
      <div class="ig-totals">
        <div><span>{e(t['regular'])}</span><b id="tReg"></b></div>
        <div><span>{e(t['overtime'])}</span><b id="tOt"></b></div>
        <div class="ig-total"><span>{e(t['total'])}</span><b id="tTot"></b></div>
        <div class="ig-total"><span>{e(t['pay'])}</span><b id="tPay"></b></div>
      </div>
      <div class="ig-actions" style="margin-top:16px">
        <button type="button" id="pdf" class="ig-btn">{e(t['pdfBtn'])}</button>
      </div>
    </form>

    <div id="after" class="callout" style="display:none;flex-direction:column;align-items:center;gap:12px;text-align:center;">
      <p style="margin:0;font-weight:bold;">{e(t['after1'])}</p>
      <p style="margin:0;">{e(t['after2'])}</p>
{badges()}
    </div>

    <h2>{e(t['tipsH'])}</h2>
    <ul>
{tips}
    </ul>
    <h2>{e(t['appH'])}</h2>
    <p>
      {e(t['app'])}
    </p>

    <h2>FAQ</h2>
{faq}
  </article>

{DOC_CSS}
  <style>
    .tc-top{{display:grid;grid-template-columns:2fr 1fr;gap:12px;margin:16px 0}}
    .tc-pay{{grid-template-columns:repeat(3,1fr)}}
    .tc-top label{{display:flex;flex-direction:column;gap:4px;font-size:13px;font-weight:600;color:var(--text-muted)}}
    .tc-scroll{{overflow-x:auto}}
    .tc-table td.tc-d{{white-space:nowrap}} .tc-table td.tc-d span{{color:var(--text-muted);font-size:13px}}
    .tc-table td:nth-child(2),.tc-table td:nth-child(3){{width:130px}} .tc-table td:nth-child(4){{width:110px}}
    .tc-table td.tc-h{{width:80px;text-align:right;font-weight:700}}
    @media (max-width:640px){{.tc-top,.tc-pay{{grid-template-columns:1fr}}.tc-table input{{padding:6px 4px}}}}
  </style>
  <script src="/assets/vendor/jspdf-4.2.1.umd.min.js" defer></script>
  <script src="/assets/vendor/roboto-latin-ext.js" defer></script>
  <script>{js}  </script>"""
    return shell(lang, rel, t["title"], t["desc"], t["h1"], base["meta"], body,
                 [ld_page(lang, rel, t["h1"], app=True), ld_faq(t["faq"])], "timecard")


def hub_page(lang):
    tb = TABS[lang]
    cards = "\n".join(f"""      <a class="hub-card" href="{tool_path(lang, rel)}"><b>{e(tb[k])}</b><span>{e(tb[k + 'D'])}</span><em>{e(tb['open'])} →</em></a>"""
                      for k, rel in TOOLS)
    more = f"\n    <h2>{e(tb['moreH'])}</h2>\n    <p>{tb['more']}</p>\n" if tb["more"] else ""
    body = f"""  <article>
    <p>{e(tb['hubIntro'])}</p>
    <div class="hub-grid">
{cards}
    </div>
{more}
    <h2>{e(tb['appH'])}</h2>
    <p>{e(tb['app'])}</p>
{badges()}
  </article>
  <style>
    .hub-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0}}
    .hub-card{{display:flex;flex-direction:column;gap:8px;padding:18px;border:1px solid var(--border-grey);border-radius:16px;background:#fff;text-decoration:none;color:var(--text-main)}}
    .hub-card:hover{{border-color:var(--primary-green)}}
    .hub-card b{{font-size:18px;color:var(--primary-green-dark)}} .hub-card span{{color:var(--text-muted);line-height:1.5;flex:1}} .hub-card em{{font-style:normal;font-weight:700;color:var(--primary-green)}}
    @media (max-width:760px){{.hub-grid{{grid-template-columns:1fr}}}}
  </style>"""
    items = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + tool_path(lang, rel), "name": tb[k]} for i, (k, rel) in enumerate(TOOLS)]}
    return shell(lang, "tools/", tb["hubTitle"], tb["hubDesc"], tb["hubH1"], tb["hubMeta"], body,
                 [ld_page(lang, "tools/", tb["hubH1"]), items], "hub")


def write(rel_path, content):
    out = os.path.join(ROOT, rel_path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(content)
    print("wrote", out)


if __name__ == "__main__":
    for lang in LANGS:
        write(tool_path(lang, "tools/invoice-generator/"), doc_page(lang, "invoice"))
        write(tool_path(lang, "tools/estimate-generator/"), doc_page(lang, "estimate"))
        write(tool_path(lang, "tools/time-card-calculator/"), timecard_page(lang))
        write(tool_path(lang, "tools/"), hub_page(lang))
