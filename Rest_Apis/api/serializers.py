from rest_framework import serializers
from students.models import Student
from employee.models import Employees

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

class EmployeesSerializers(serializers.ModelSerializer):
    class Meta:
        model  = Employees
        fields = '__all__'
