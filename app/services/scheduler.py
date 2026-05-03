from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.database import SessionLocal
from app.models import Aspirante
from app.services.scraper import scrape_passport_ids, find_matches
from app.services.email_notifier import send_notification_email


async def check_and_notify():
    """
    Función que se ejecuta cada hora:
    1. hace scraping de la página
    2. busca coincidencias con pasaportes almacenados
    3. envía email a quienes encontraron coincidencia
    """
    print("Iniciando verificación de becarios...")

    db = SessionLocal()
    try:
        scraped_passports = await scrape_passport_ids()
        if not scraped_passports:
            print("No se encontraron passport_ids en el scraping")
            return

        pending_aspirantes = db.query(Aspirante).filter(Aspirante.notificado == False).all()

        for aspirante in pending_aspirantes:
            if not aspirante.passport_id.capitalize() in scraped_passports:  # Si no tiene passport_id, saltar
                continue  # Si no tiene
            success = send_notification_email(aspirante.email, aspirante.passport_id)
            if success:
                aspirante.notificado = True

        db.commit()
        print(f"Verificación completada. {len(pending_aspirantes)} aspirantes verificados.")
    except Exception as e:
        print(f"Error en scheduler: {e}")
    finally:
        db.close()


def start_scheduler():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(check_and_notify, "interval", minutes=1)
    scheduler.start()
    print("Scheduler iniciado. Se ejecutará cada hora.")
    return scheduler