from django.urls import path
from .views import register_view, confirm_email_view, profile

app_name = 'users'

urlpatterns = [
    path('register/', register_view, name='register'),
    path('confirm/<str:code>/', confirm_email_view, name='confirm_email'),
    path('profile/', profile, name='profile'),
]