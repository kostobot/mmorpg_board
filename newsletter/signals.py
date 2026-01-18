from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings

from .models import Subscription

User = settings.AUTH_USER_MODEL


@receiver(post_save, sender=User)
def create_subscription(sender, instance, created, **kwargs):
    if created:
        Subscription.objects.create(user=instance)
