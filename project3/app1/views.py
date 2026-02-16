from django.shortcuts import render

# Create your views here.
def first(request):
    a=100
    b=200
    response=render(request,"welcome.html",context={})
    return response 
def add(request):
    n1=10
    n2=20
    n3=n1+n2
    response=render(request,"add_res.html",context={'n1':n1,'n2':n2,'n3':n3})
    return response