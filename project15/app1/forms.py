from django import forms
class PersonForm(forms.Form):
    name= forms.CharField(max_length=20)
    email=forms.EmailField()
    def clean_name(self):
        name=self.cleaned_data['name']
        if name.isupper():
            return name
        else:
            raise forms.ValidationError("Name must be in uppercase")