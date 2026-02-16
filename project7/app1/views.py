from django.shortcuts import render

# Create your views here.
def student(request):
    student_data={'rollno':1,'name':'AKASH','course':'PYTHON',}
    response=render(request,"studentinfo.html",context=student_data)
    return response