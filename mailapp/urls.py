from django.urls import path
from . import views

urlpatterns = [
    path('/', views.inbox, name='inbox'),
    path('inbox/', views.inbox, name='inbox'),
    path('compose/', views.send_email, name='compose'),
    path('sent/', views.sent_emails, name='sent'),
    path('email/<int:email_id>/', views.email_detail, name='email_detail'),
    path('register/', views.register, name='register'),
]