from django.urls import path  
from app1.views import login,logout 
urlpatterns=[ 
    path('login/',login), 
    path('logout/',logout), 
] 