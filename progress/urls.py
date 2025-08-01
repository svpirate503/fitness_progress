from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create-category/', views.create_category, name='create_category'),
    path('create-exercise/', views.create_exercise, name='create_exercise'),
    path('category/<int:category_id>/exercises/', views.get_category_exercises, name='get_category_exercises'),
    path('exercise/<int:exercise_id>/edit/', views.edit_exercise, name='edit_exercise'),
    path('exercise/<int:exercise_id>/series/', views.get_exercise_series, name='get_exercise_series'),
    path('exercise/<int:exercise_id>/series/create/', views.create_series, name='create_series'),
    path('exercises/', views.get_all_exercises, name='get_all_exercises'),
    path('create-reto/', views.create_reto, name='create_reto'),
    path('retos/', views.get_retos, name='get_retos'),
    path('reto/<int:reto_id>/progress/', views.get_reto_progress, name='get_reto_progress'),
    path('reto/<int:reto_id>/progress/add/', views.add_reto_progress, name='add_reto_progress'),
]
