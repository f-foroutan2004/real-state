from django.urls import path
from . import views

urlpatterns = [
    path(
        'property/<int:pk>/request/',
        views.request_create_view,
        name='request_create'
    ),
    path('my-requests/', views.request_list_view, name='request_list'),
    path(
    '<int:pk>/approve/',
    views.request_status_update_view,
    {'status': 'approved'},
    name='request_approve'
),

path(
    '<int:pk>/reject/',
    views.request_status_update_view,
    {'status': 'rejected'},
    name='request_reject'
),
path('my-requests/customer/', views.my_requests_view, name='my_requests'),
]