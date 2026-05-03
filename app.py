"""
Autoteile Günkel Aachen — Webseite
Flask-App, Python 3
"""

import os
import smtplib
from email.message import EmailMessage
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-key-bitte-in-produktion-aendern")

# Mail-Konfig (in Produktion über Umgebungsvariablen setzen)
MAIL_HOST = os.environ.get("MAIL_HOST", "")
MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
MAIL_USER = os.environ.get("MAIL_USER", "")
MAIL_PASS = os.environ.get("MAIL_PASS", "")
MAIL_TO = os.environ.get("MAIL_TO", "info@autoteile-guenkel.de")


# ---------------------------------------------------------------------------
# Routen
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    """Startseite."""
    return render_template("index.html")


@app.route("/sortiment")
def sortiment():
    return render_template("sortiment.html")


@app.route("/service")
def service():
    return render_template("service.html")


@app.route("/ueber-uns")
def ueber_uns():
    return render_template("ueber-uns.html")


@app.route("/kontakt")
def kontakt():
    return render_template("kontakt.html")


@app.route("/impressum")
def impressum():
    return render_template("impressum.html")


@app.route("/datenschutz")
def datenschutz():
    return render_template("datenschutz.html")


# ---------------------------------------------------------------------------
# Anfrage-Formular
# ---------------------------------------------------------------------------

@app.route("/anfrage", methods=["POST"])
def anfrage():
    """Verarbeitet das Anfrage-Formular und sendet eine E-Mail."""
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    fahrzeug = request.form.get("fahrzeug", "").strip()
    nachricht = request.form.get("nachricht", "").strip()

    # Honeypot gegen Bots
    if request.form.get("website"):
        return redirect(url_for("index"))

    if not name or not email or not nachricht:
        flash("Bitte füllen Sie Name, E-Mail und Nachricht aus.", "error")
        return redirect(url_for("kontakt"))

    # E-Mail zusammenbauen
    msg = EmailMessage()
    msg["Subject"] = f"Neue Anfrage von {name}"
    msg["From"] = MAIL_USER or "noreply@autoteile-guenkel.de"
    msg["To"] = MAIL_TO
    msg["Reply-To"] = email
    msg.set_content(
        f"Name: {name}\n"
        f"E-Mail: {email}\n"
        f"Fahrzeug: {fahrzeug or '-'}\n\n"
        f"Nachricht:\n{nachricht}\n\n"
        f"---\nGesendet am {datetime.now().strftime('%d.%m.%Y %H:%M')}"
    )

    # Senden — wenn Mail-Konfig vorhanden, sonst nur loggen
    try:
        if MAIL_HOST and MAIL_USER and MAIL_PASS:
            with smtplib.SMTP(MAIL_HOST, MAIL_PORT) as server:
                server.starttls()
                server.login(MAIL_USER, MAIL_PASS)
                server.send_message(msg)
        else:
            # Lokal/Dev: nur in Konsole loggen
            print("=== ANFRAGE (Mail nicht konfiguriert) ===")
            print(msg)
            print("==========================================")

        flash("Vielen Dank! Wir melden uns schnellstmöglich bei Ihnen.", "success")
    except Exception as e:
        app.logger.error(f"Mail-Fehler: {e}")
        flash(
            "Leider konnten wir Ihre Anfrage nicht senden. "
            "Bitte rufen Sie uns an: 0241 20941",
            "error",
        )

    return redirect(url_for("kontakt") + "#anfrage")


# ---------------------------------------------------------------------------
# Context Processor — globale Template-Variablen
# ---------------------------------------------------------------------------

@app.context_processor
def inject_globals():
    return {
        "current_year": datetime.now().year,
        "firma": {
            "name": "Ernst Günkel Autoteile-Großhandel",
            "inhaber": "Inh. Dirk Formanns e.K.",
            "strasse": "Roermonder Str. 280",
            "plz_ort": "52072 Aachen-Laurensberg",
            "tel": "0241 20941",
            "tel_link": "024120941",
            "email": "info@autoteile-guenkel.de",
            "oeffnung_woche": "Mo–Fr 8:00–17:30",
            "oeffnung_sa": "Sa 9:00–13:00",
        },
    }


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
