import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings


def send_email(to_email: str, subject: str, body: str) -> bool:
    """
    Envía un correo electrónico.
    """
    if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        print("Email no configurado. Saltando envío.")
        return False

    try:
        msg = MIMEMultipart()
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            print(f"Enviando email a {to_email} con usuario {settings.SMTP_USER} y password {(settings.SMTP_PASSWORD)}")
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)

        print(f"Email enviado a {to_email}")
        return True
    except Exception as e:
        print(f"Error enviando email a {to_email}: {e}")
        return False


def send_notification_email(to_email: str, passport_id: str) -> bool:
    """
    Envía correo de notificación cuando se encuentra coincidencia.
    """
    subject = "¡Felicidades! Ya estás inscrito en el programa de becarios"
    body = f"""
    Hola,

    Buenas noticias. Se ha encontrado una coincidencia con tu identificador de pasaporte: {passport_id}.

    Ya estás inscrito en el programa de becarios CONAHCYT.

    ¡Felicitaciones!

    ---
    Bot Becarios CONAHCYT
    """
    return send_email(to_email, subject, body)