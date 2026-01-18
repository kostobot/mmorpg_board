from django.urls import path
from .views import (
    response_create_view,
    responses_to_my_posts_view,
    response_accept_view,
    response_reject_view,
)

app_name = 'responses'

urlpatterns = [
    path('create/<int:post_id>/', response_create_view, name='create'),
    path('my/', responses_to_my_posts_view, name='my_responses'),
    path('<int:response_id>/accept/', response_accept_view, name='accept'),
    path('<int:response_id>/reject/', response_reject_view, name='reject'),
]
