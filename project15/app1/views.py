from django.shortcuts import render
from django.http import HttpResponse
from app1.forms import PersonForm
# Create your views here.

def home(request):
    pform=PersonForm()
    response=render(request,"person_temp.html",context={'pform':pform})
    return response

def home1(request):
    pform=PersonForm({'name':"Akash",'email':"sky12@gmail.com"})
    response=render(request,"person_temp.html",context={'pform':pform})
    return response

def home2(request):
    if request.method=="GET":
        pform=PersonForm()
        response=render(request,"person_temp.html",context={'pform':pform})
        return response
    else:
        f=PersonForm(request.POST)
        if f.is_valid():
            response=HttpResponse("<h1>Valid Data</h1>")
            return response
        else:
            response=HttpResponse("<h1>Invalid Data</h1>")
            return response