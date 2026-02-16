from django.urls import path
from app1.views import welcome
urlpatterns=[
    path('test/',welcome),
]