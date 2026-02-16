from django import forms
def isvalidjob(job):
    if job not in['manager','clerk','hr']:
        raise forms.ValidationError("Job must be manager, clerk , hr")
def isalpha(s):
    if not s.isalpha():
        raise forms.ValidationError("Must contains only alphabets")
class EmployeeForm(forms.Form):
    empno=forms.IntegerField()
    ename=forms.CharField(max_length=40)
    job=forms.CharField(max_length=20)
    salary=forms.FloatField()
    def clean_ename(self):
        ename=self.cleaned_data.get('ename')
        if not ename.isalpha():
            raise forms.ValidationError("Employeename must contains only Alphabets")
        return job
    def clean_job(self):
        job=self.cleaned_data.get('job')
        if job not in ['manager','hr','clerk']:
            raise forms.ValidationError("Job must be manager, hr, clerk")
        return job
    def clean(self):
        cleaned_data=super().clean()
        empno=cleaned_data.get('empno')
        salary=cleaned_data.get('salary')
        if empno<=0:
            raise forms.ValidationError("Employee No should not be -ve")
        if salary<=0:
            raise forms.ValidationError("Employee salary should not be -ve")
        return cleaned_data
    