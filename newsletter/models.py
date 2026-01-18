from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL


class Subscription(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='subscription'
    )
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        status = 'active' if self.is_active else 'inactive'
        return f'Subscription: {self.user} ({status})'
    
    
class Newsletter(models.Model):
    subject = models.CharField(max_length=255)
    body = models.TextField()

    is_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject