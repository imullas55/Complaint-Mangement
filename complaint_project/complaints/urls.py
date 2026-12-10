from django.urls import path
from .import views

urlpatterns = [
    path('register/',views.register,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('', views.complaint_list, name='complaint_list'),
    path('add/', views.add_complaint, name='add_complaint'),
    path('update/<int:id>/', views.update_complaint, name='update_complaint'),
    path('delete/<int:id>/', views.delete_complaint, name='delete_complaint'),
]