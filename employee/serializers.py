from rest_framework import serializers
from .models import Department,Employee,LeaveApplication



class EmployeeSerializer(serializers.ModelSerializer):
    payable_salary = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ['emp_id','name','basesalary','departmentID','payable_salary']

    def get_payable_salary(self,obj):
        return obj.payable_salary()

class DepartmentSerializer(serializers.ModelSerializer):
    employees = EmployeeSerializer(many = True,read_only = True)    
    class Meta:
        model = Department
        fields = '__all__'

class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveApplication
        fields = '__all__'

