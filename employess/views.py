from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializer import EmployeeSerialier, EmployeeUpdateSerializer
from .services import EmployeeService

services = EmployeeService()
class EmployeeListAPIView(APIView):

    def post(self, request):

        serialzier = EmployeeUpdateSerializer(data=request.data)

        if serialzier.is_valid():
            employee = services.add_employee(serialzier.validated_data)
            return Response(employee, status=status.HTTP_201_CREATED)
        
        return Response(serialzier.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):

        employees = services.get_all_employees()
        return Response(employees, status=status.HTTP_200_OK)

class EmployeeDetailAPIView(APIView):

    def get(self, request, emp_id):

        employee = services.get_employee_by_id(emp_id)
        print(employee, "employee")
        if employee:
            return Response(employee, status=status.HTTP_200_OK)
        return Response({"detail": "Employee not found."}, status=status.HTTP_404_NOT_FOUND)
    
    def put(self, request, emp_id):
        serialzier = EmployeeUpdateSerializer(data=request.data)

        if serialzier.is_valid():
            updated_employee = services.update_employee(emp_id, serialzier.validated_data)
            if updated_employee:
                return Response(updated_employee, status=status.HTTP_200_OK)
            return Response({"detail": "Employee not found."}, status=status.HTTP_404_NOT_FOUND)
        
        return Response(serialzier.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, emp_id):
        serialzier = EmployeeUpdateSerializer(data=request.data, partial=True)

        if serialzier.is_valid():
            updated_employee = services.update_employee(emp_id, serialzier.validated_data)
            if updated_employee:
                return Response(updated_employee, status=status.HTTP_200_OK)
            return Response({"detail": "Employee not found."}, status=status.HTTP_404_NOT_FOUND)
        
        return Response(serialzier.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, emp_id):

        deleted_employee = services.delete_employee(emp_id)
        if deleted_employee:
            return Response(deleted_employee, status=status.HTTP_200_OK)
        return Response({"detail": "Employee not found."}, status=status.HTTP_404_NOT_FOUND)