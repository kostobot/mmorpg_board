from django.urls import path
from .views import (
    post_list_view,
    post_detail_view,
    post_create_view,
    post_update_view,
)

app_name = 'posts'

urlpatterns = [
    path('', post_list_view, name='list'),
    path('<int:pk>/', post_detail_view, name='detail'),
    path('create/', post_create_view, name='create'),
    path('<int:pk>/edit/', post_update_view, name='update'),
]
