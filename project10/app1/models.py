from django.db import models

# Create your models here.
class Person(models.Model):
    name=models.CharField(max_length=30)
    age=models.IntegerField()

class Course(models.Model):
    cname=models.CharField(max_length=20)
    fee=models.FloatField()
