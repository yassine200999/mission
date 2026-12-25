from django.contrib import admin
from django.urls import include, path
from mis import views
urlpatterns = [
path('tasks/', views.get_tasks, name='get_tasks'),
path('tasks/<int:task_id>/', views.get_task, name='get_task'),
path('tasks/create/', views.create_task, name='create_task'),
path('tasks/<int:task_id>/update/', views.update_task, name='update_task'),
path('tasks/<int:task_id>/delete/', views.delete_task, name='delete_task'),]