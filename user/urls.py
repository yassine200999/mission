from django.urls import path
from user import views
urlpatterns = [
    path('create/', views.create_user, name='create_user'),
    path('details/<int:pk>/', views.get_user_details, name='get_user_details'),
    path('all/', views.get_all, name='get_all_users'),
    path('update/<int:pk>/', views.update_user, name='update_user'),
    path('delete/<int:pk>/', views.delete_user, name='delete_user'),
    path('login/', views.login_user, name='login_user'),
    path('logout/', views.logout_user, name='logout_user')
]