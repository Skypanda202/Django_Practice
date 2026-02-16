from django.shortcuts import render
from app1.models import Employee

# Create your views here.
def empadd(request):
    empno=int(request.GET.get('empno'))
    ename=request.GET.get('ename')
    job=request.GET.get('job')
    salary=float(request.GET.get('salary'))
    Employee.objects.create(empno=empno,ename=ename,job=job,salary=salary)
    response=render(request,"empadd.html",context={'message':'Employee Created'})
    return response

def home(request):
    response=render(request,"empadd.html",context={})
    return response

def emp_list(request):
    employees =Employee.objects.all()
    response= render(request, "emplist.html", context={'employees':employees})
    return response

def emp_job(request):
    job=request.GET.get("job")
    employees=Employee.objects.filter(job=job)
    response=render(request,"displayjob.html",context={'employees':employees})
    return response

def viewjob(request):
    response=render(request,"empjob.html",context={})
    return response

