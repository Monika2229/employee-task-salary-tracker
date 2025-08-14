# Employee Task & Salary Tracker

class Employee:
    def __init__(self, name, role, rate):
        self.name = name
        self.role = role
        self.rate = rate
        self.hours = 0

    def add_hours(self, hours):
        self.hours = self.hours + hours

    def calculate_salary(self):
        return self.hours * self.rate

    def show_details(self):
        print("Name:", self.name)
        print("Role:", self.role)
        print("Hours Worked:", self.hours)
        print("Salary: ₹", self.calculate_salary())
        print("----------------------")


employees = []

while True:
    print("\n1. Add Employee")
    print("2. Record Hours")
    print("3. Show All Employees")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        role = input("Enter role: ")
        rate = float(input("Enter hourly rate: "))
        emp = Employee(name, role, rate)
        employees.append(emp)
        print("Employee added successfully.")

    elif choice == "2":
        name = input("Enter employee name: ")
        found = False
        for emp in employees:
            if emp.name == name:
                hrs = float(input("Enter hours worked today: "))
                emp.add_hours(hrs)
                print("Hours updated.")
                found = True
                break
        if found == False:
            print("Employee not found.")

    elif choice == "3":
        if len(employees) == 0:
            print("No employees found.")
        else:
            for emp in employees:
                emp.show_details()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice.")

