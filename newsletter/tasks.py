from celery import shared_task
from .models import Newsletter
from .services import send_newsletter


@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=30, retry_kwargs={'max_retries': 3})
def send_newsletter_task(self, newsletter_id):
    newsletter = Newsletter.objects.get(id=newsletter_id)

    if newsletter.status != Newsletter.DRAFT:
        return

    newsletter.status = Newsletter.SENDING
    newsletter.save(update_fields=['status'])

    send_newsletter(newsletter)

    newsletter.status = Newsletter.SENT
    newsletter.save(update_fields=['status'])

