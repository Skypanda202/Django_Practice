from django.shortcuts import render
from app1.models import Employee, Dept
# Create your views here.
def emphomeview(request):
    response= render(request,"emphome.html",context={})
    return response

def empview(request):
    empno=request.GET.get('empno')
    qs=Employee.objects.filter(empno=empno)
    if qs.count()==0:
        response=render(request,"emphome.html",context={'msg':'Invalid Emp No'})
    else:
        response=render(request,"empdisplay.html",context={'qs':qs})
    return response