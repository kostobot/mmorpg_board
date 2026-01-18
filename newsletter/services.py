from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from .models import Subscription


def send_newsletter(newsletter):
    subscriptions = Subscription.objects.filter(is_active=True).select_related('user')

    recipients = [
        sub.user.email
        for sub in subscriptions
        if sub.user.email
    ]

    if not recipients:
        return 0

    send_mail(
        subject=newsletter.subject,
        message=newsletter.body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=recipients,
        fail_silently=False,
    )

    newsletter.is_sent = True
    newsletter.sent_at = timezone.now()
    newsletter.save(update_fields=('is_sent', 'sent_at'))

    return len(recipients)
