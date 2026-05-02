from . import views
from django.urls import path,include

urlpatterns = [
  
    path('',views.index,name='login-url'),
    path('register/',views.register,name='register'),
    path('dashboard/',views.dashboard,name='dashboard'),
]
