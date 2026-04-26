from django.urls import path # هذا هو السطر الذي كان ينقصك
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('add/', views.add_task, name='add_task'),
]