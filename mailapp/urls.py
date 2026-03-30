from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox, name='inbox'),
    path('compose/', views.send_email, name='compose'),
    path('sent/', views.sent_emails, name='sent'),
]