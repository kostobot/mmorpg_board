from django.contrib import admin
from django.utils.html import format_html
from django.contrib import messages

from .models import Newsletter
from .services import send_newsletter
from django.urls import path
from django.shortcuts import redirect, get_object_or_404


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ('id', 'subject', 'is_sent', 'sent_at', 'send_button')
    readonly_fields = ('is_sent', 'sent_at', 'created_at')

    def send_button(self, obj):
        if obj.is_sent:
            return 'Отправлено'
        return format_html(
            '<a class="button" href="send/{}/">Отправить</a>',
            obj.id
        )

    send_button.short_description = 'Действие'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                'send/<int:newsletter_id>/',
                self.admin_site.admin_view(self.send_newsletter_view),
                name='newsletter-send',
            ),
        ]
        return custom_urls + urls

    def send_newsletter_view(self, request, newsletter_id):
        newsletter = get_object_or_404(Newsletter, id=newsletter_id)

        if newsletter.is_sent:
            self.message_user(
                request,
                'Эта рассылка уже была отправлена',
                level=messages.WARNING
            )
            return redirect('..')

        count = send_newsletter(newsletter)

        self.message_user(
            request,
            f'Рассылка отправлена {count} подписчикам',
            level=messages.SUCCESS
        )
        return redirect('..')