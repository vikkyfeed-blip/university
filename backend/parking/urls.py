from django.urls import path
from . import views

urlpatterns = [
    path('tariff/', views.tariff),
    path('sessions/', views.sessions),
    path('sessions/<int:pk>/end/', views.end_session),
]
