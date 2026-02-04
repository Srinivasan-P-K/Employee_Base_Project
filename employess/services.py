from rest_framework.response import Response
class EmployeeService:

    def __init__(self):
        
        self.employees = []

        print("Service initialized", self.employees)
    def add_employee(self, employee_data):
        
        emp_id = employee_data.get('emp_id')
        if any(emp['emp_id'] == emp_id for emp in self.employees):
            raise Response("Employee with this ID already exists.")
        self.employees.append(employee_data)

        return employee_data
    
    def get_all_employees(self):
        return self.employees
    
    def get_employee_by_id(self, emp_id):
        print(self.employees, "employees list")
        for emp in self.employees:
            if emp['emp_id'] == emp_id:
                return emp
        return None
    
    def update_employee(self, emp_id, updated_data):
        for index, emp in enumerate(self.employees):
            if emp['emp_id'] == emp_id:
                self.employees[index].update(updated_data)
                return self.employees[index]
        return None
    
    def delete_employee(self, emp_id):
        for index, emp in enumerate(self.employees):
            if emp['emp_id'] == emp_id:
                return self.employees.pop(index)
        return None