from django.core.mail import send_mail
from django.conf import settings


def send_new_response_email(post_author_email, post_title):
    send_mail(
        subject='Новый отклик на ваше объявление',
        message=f'На объявление "{post_title}" пришёл новый отклик.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[post_author_email],
        fail_silently=False,
    )


def send_response_status_email(response_author_email, post_title, status):
    if status == 'accepted':
        subject = 'Ваш отклик принят'
        message = f'Ваш отклик на объявление "{post_title}" был принят.'
    else:
        subject = 'Ваш отклик отклонён'
        message = f'Ваш отклик на объявление "{post_title}" был отклонён.'

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[response_author_email],
        fail_silently=False,
    )
