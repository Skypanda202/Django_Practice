from django.shortcuts import render
from app1.form import EmployeeForm
# Create your views here.
def empview(request):
    if request.method=="POST":
        form=EmployeeForm(request.POST)
        if form.is_valid():
            response=render(request,"s.html")
            return response
        else:
            response=render(request,"emp_temp.html",context={'form':form})
            return response
    else:
        form=EmployeeForm()
        response=render(request,"emp_temp.html",context={'form':form})
        return response