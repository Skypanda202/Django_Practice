from django.shortcuts import render

# Create your views here.
def add(request,n1,n2):
    n3=n1+n2
    print(request.GET)
    response=render(request,"result.html",context={'n1':n1,'n2':n2,'n3':n3})
    return response