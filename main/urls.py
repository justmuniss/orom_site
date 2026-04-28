from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('history/', views.history, name='history'),
    path('teachers/', views.teachers, name='teachers'),
    path('students/', views.students, name='students'),
    path('events/', views.events, name='events'),
]