from django.db import models

class Employees(models.Model):
    employee_id = models.CharField(max_length=10)
    employee_name = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.employee_name
