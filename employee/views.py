from django.shortcuts import render,get_object_or_404
from rest_framework import viewsets
from .models import Employee,Department,LeaveApplication
from .serializers import EmployeeSerializer,DepartmentSerializer,LeaveSerializer
from rest_framework.response import Response
from rest_framework.decorators import action


class DepartmentView(viewsets.ModelViewSet):
    model = Department
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class EmployeeView(viewsets.ModelViewSet):
    model = Employee
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    @action(detail=False, methods=['get'], url_path='top_gainer/(?P<dept_id>[^/.]+)')
    def top_gainer(self,request,dept_id = None):
        department = get_object_or_404(Department,dept_id = dept_id)
        top_gainer = department.employees.order_by('-basesalary').first()

        if top_gainer:
            serializer = self.get_serializer(top_gainer)
            Response({
                    "department": department.dept_name,
                    "top_gainer": serializer.data
                })
            return Response({"msg": "No employees found in this department"})

class LeaveApplicationView(viewsets.ModelViewSet):
    model = LeaveApplication
    queryset = LeaveApplication.objects.all()
    serializer_class = LeaveSerializer


