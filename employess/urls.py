from django.contrib import admin
from django.urls import path, include

from employess.views import EmployeeListAPIView, EmployeeDetailAPIView

urlpatterns = [
    path('employees/', EmployeeListAPIView.as_view(), name='employee-list'),
    path('employees/<int:emp_id>/', EmployeeDetailAPIView.as_view(), name='employee-detail'),
]