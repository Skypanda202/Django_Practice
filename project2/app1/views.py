from django.shortcuts import render
from django.http import HttpResponse 
import datetime 
# Create your views here.
def login(request): 
    dt=datetime.datetime.now() 
    output=f'''<html> 
    <body bgcolor=cyan> 
    <h2>The current Date and Time of login is {dt}</h2> 
    <h2>This is login Page</h2> 
    </body></html>''' 
    response=HttpResponse(output) 
    return response  
def logout(request): 
    dt=datetime.datetime.now() 
    output=f'''<html> 
    <body bgcolor=yellow> 
    <h2>The current date and time for logout is {dt}</h2> 
    <h2>This is logout page</h2> 
    </body></html>''' 
    response=HttpResponse() 
    response.write(output) 
    return response  