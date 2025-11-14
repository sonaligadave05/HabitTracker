from django.urls import path
from . import views

urlpatterns = [
    path('', views.habit_list, name='habit_list'),
    path('add/', views.add_habit, name='add_habit'),
    path('edit/<int:id>/', views.edit_habit, name='edit_habit'),
    path('delete/<int:id>/', views.delete_habit, name='delete_habit'),
    path('mark/<int:id>/', views.mark_completed, name='mark_completed'),
]
