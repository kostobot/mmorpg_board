from django.contrib import admin
from .models import User, EmailConfirmation


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'is_active')
    search_fields = ('username', 'email')


@admin.register(EmailConfirmation)
class EmailConfirmationAdmin(admin.ModelAdmin):
    list_display = ('user', 'code', 'is_confirmed', 'created_at')
    list_filter = ('is_confirmed',)