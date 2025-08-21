from django.db import models
import uuid

# Create your models here.
class Department(models.Model):
    dept_id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    dept_name = models.CharField(max_length=50)

    def __str__(self):
        return self.dept_name
    
class Employee(models.Model):
    emp_id = models.IntegerField()
    name = models.CharField(max_length = 50)
    basesalary = models.IntegerField()
    departmentID = models.ForeignKey(Department,on_delete=models.CASCADE,related_name='employees')

    def __str__(self):
        return self.name
    

    
class LeaveApplication(models.Model):
    emp_ID = models.ForeignKey(Employee,on_delete=models.CASCADE)
    month = models.CharField(max_length=5)
    year = models.CharField(max_length=5)
    leaves = models.IntegerField()

    


