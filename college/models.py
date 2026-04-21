from django.db import models

# Create your models here.
class Student(models.Model):
    rollno = models.IntegerField()
    name = models.CharField(max_length=20)
    branch = models.CharField(max_length=25)
    percentage = models.FloatField()
    pursuing_year = models.IntegerField()
