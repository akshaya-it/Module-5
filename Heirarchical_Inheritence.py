class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age


class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print(f"Employee ID: {self.employee_id} | Name: {self.getName()} | Age: {self.getAge()} | Department: {self.department}")


class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print(f"Patient ID: {self.patient_id} | Name: {self.getName()} | Age: {self.getAge()} | Disease: {self.disease}")


emp_name = input("Enter Employee Name: ")
emp_age = int(input("Enter Employee Age: "))
emp_id = input("Enter Employee ID: ")
emp_dept = input("Enter Employee Department: ")
emp = Employee(emp_name, emp_age, emp_id, emp_dept)

pat_name = input("Enter Patient Name: ")
pat_age = int(input("Enter Patient Age: "))
pat_id = input("Enter Patient ID: ")
pat_disease = input("Enter Patient Disease: ")
pat = Patient(pat_name, pat_age, pat_id, pat_disease)

print("\n--- Employee Details ---")
emp.getEmployeeDetails()
print("--- Patient Details ---")
pat.getPatientDetails()
