from rest_framework import serializers
from DRF.models import Student
from employees.models import Employee


class studentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class employeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'