"""
Definition of urls for 基于python_yolo训练模型水表识别.
"""

from datetime import datetime
from django.urls import path
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from app import forms, views


urlpatterns = [
    
    path('', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('regsiter', views.regsiter, name='regsiter'),    

    path('adminUsers', views.adminUsers, name='adminUsers'),
    path('adminUsersAdd/', views.adminUsersAdd, name='adminUsersAdd'),
    path('adminUsersEdit/', views.adminUsersEdit, name='adminUsersEdit'),  
    path('adminUsersDelete/', views.adminUsersDelete, name='adminUsersDelete'), 
    
    path('adminUsersRecognition/', views.adminUsersRecognition, name='adminUsersRecognition'),  
    path('adminUsersRecognitionDelete', views.adminUsersRecognitionDelete, name='adminUsersRecognitionDelete'),      
 

    path('usersImage/', views.usersImage, name='usersImage'),         
    path('usersImageAdd/', views.usersImageAdd, name='usersImageAdd'),   
    path('usersImageEdit', views.usersImageEdit, name='usersImageEdit'),   
    path('usersImageDelete', views.usersImageDelete, name='usersImageDelete'),       

    path('usersRecognition', views.usersRecognition, name='usersRecognition'),     
    
    #path('admin/', admin.site.urls),
]
