from django.contrib import admin
from .models import Response


@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('text',)