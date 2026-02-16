from django.urls import path  
from app2.views import add,sub 
urlpatterns=[ 
    path('sum/',add), 
    path('diff/',sub), 
]