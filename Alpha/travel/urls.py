from django.urls import path
from . import views

urlpatterns = [
   path('', views.index, name='home'),
  # 👈 use views.index instead of views.home
]
