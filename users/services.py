from django.core.mail import send_mail
from django.conf import settings


def send_confirmation_email(email, code):
    confirm_link = f'http://127.0.0.1:8000/users/confirm/{code}/'

    send_mail(
        subject='Подтверждение регистрации',
        message=f'Перейдите по ссылке для подтверждения:\n{confirm_link}',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )