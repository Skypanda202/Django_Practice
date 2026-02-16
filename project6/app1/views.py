from django.shortcuts import render

# Create your views here.
def add(request,**kwargs):
    s=0
    for values in kwargs.values():
        s=s+values
    response=render(request,"result.html",context={'total':s})
    return response