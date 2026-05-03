# Autoteile Günkel — Webseite

Flask + Bootstrap 5 + Jinja2 Templates.

## Lokal starten

```bash
# Virtual Environment erstellen (empfohlen)
python -m venv .venv

# Aktivieren — Windows PowerShell
.venv\Scripts\Activate.ps1

# Aktivieren — Linux/Mac
source .venv/bin/activate

# Dependencies installieren
pip install -r requirements.txt

# Dev-Server starten
python app.py
```

Dann öffnen: http://localhost:5000

## Projektstruktur

```
guenkel-flask/
├── app.py                  # Flask-App, Routen, Mail-Versand
├── requirements.txt        # Python-Dependencies
├── templates/
│   ├── base.html           # Layout (Header, Footer, Bootstrap CDN)
│   ├── index.html          # Startseite
│   ├── sortiment.html      # Sortimentsübersicht
│   ├── service.html        # Serviceleistungen
│   ├── ueber-uns.html      # Über uns
│   ├── kontakt.html        # Kontakt + Anfrageformular
│   ├── impressum.html      # Impressum (Platzhalter — anpassen!)
│   └── datenschutz.html    # Datenschutz (Platzhalter — anpassen!)
└── static/
    ├── css/custom.css      # Eigene Styles über Bootstrap
    ├── js/                 # (für später)
    └── images/             # Bilder vom Laden / Lager
```

## Anfrageformular — Mail einrichten

Damit das Formular wirklich Mails versendet, Umgebungsvariablen setzen:

```bash
# Linux/Mac
export MAIL_HOST="smtp.your-provider.de"
export MAIL_PORT="587"
export MAIL_USER="anfragen@autoteile-guenkel.de"
export MAIL_PASS="dein-passwort"
export MAIL_TO="info@autoteile-guenkel.de"
export SECRET_KEY="lange-zufaellige-zeichenfolge"

# Windows PowerShell
$env:MAIL_HOST = "smtp.your-provider.de"
$env:MAIL_PORT = "587"
# usw.
```

Ohne diese Variablen wird die Anfrage nur in der Konsole geloggt (gut zum Testen).

## Was noch zu tun ist

- [ ] Logo einfügen (statt "G"-Kasten)
- [ ] Echte Bilder vom Laden in `static/images/` einbauen
- [ ] Texte in `ueber-uns.html` durch echte Inhalte ersetzen
- [ ] Impressum vom Inhaber rechtlich prüfen lassen
- [ ] Datenschutzerklärung anpassen / generieren lassen
- [ ] SMTP-Daten für Mail-Versand vom Hoster bekommen
- [ ] Auf Hetzner Cloud Server deployen (siehe DEPLOYMENT.md später)

## Stack-Info

- **Python 3.10+** (sollte mit allem ab 3.10 laufen)
- **Flask 3.0** (Web-Framework)
- **Bootstrap 5.3.8** (via CDN, kein Build-Step)
- **Bootstrap Icons** (via CDN)
- **Jinja2** (Template-Engine, kommt mit Flask)
- **gunicorn** (für Produktion auf Linux-Server)
