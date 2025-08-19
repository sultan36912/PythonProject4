from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback_form, name='feedback_form'),
    path('feedbacks/', views.feedback_list, name='feedback_list'),
]