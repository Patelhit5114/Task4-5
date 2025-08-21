from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register('employee',views.EmployeeView,basename='employee')
router.register('department',views.DepartmentView,basename='department')
router.register('leave',views.LeaveApplicationView, basename='leave')


urlpatterns = [
    path('',include(router.urls)),
]
