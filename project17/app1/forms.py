from django import forms
from django.core.validators import MaxLengthValidator,MinLengthValidator
from django.core.validators import MaxValueValidator, MinValueValidator
from django.core.validators import EmailValidator

def isalpha(name):
    if not name.isalpha():
        raise forms.ValidationError("Should Contain Only Alphabets")
    return name
class PersonForm(forms.Form):
    name=forms.CharField(validators=[MinLengthValidator(2,message="Name must contain atleast 2 letters"),isalpha])
    age=forms.IntegerField(validators=[MinValueValidator(18,message="age must >=18"),MaxValueValidator(100,message="age must <100")])
    email=forms.CharField(validators=[EmailValidator(message="Invalid Email Pattern")])
    