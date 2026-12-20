from django.db import models

# Create your models here.
from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)


class EmployeeLog(models.Model):
    message = models.CharField(max_length=200)