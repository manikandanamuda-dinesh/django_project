from django.db import models


# Create your models here.
class Datas(models.Model):
    studentName=models.CharField(max_length=25)
    studentId=models.IntegerField()
    Mail=models.CharField(max_length=50)
    Contacts=models.IntegerField()
