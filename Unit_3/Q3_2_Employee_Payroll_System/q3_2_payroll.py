"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 3
Question Number: 3.2
Title: University Employee & Payroll System
"""


class Employee:
    """Base class for all university employees."""

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        """Monthly salary. Subclasses override this method."""
        return self.base_salary

    def display_info(self):
        """Print basic employee details. Subclasses extend this."""
        print(f"ID: {self.emp_id} | Name: {self.name} | "
              f"Department: {self.department} | Type: {self.employee_type()}")

    def employee_type(self):
        return "Employee"


class FullTimeEmployee(Employee):
    """
    Full-time employee.
    Salary = base_salary + HRA + DA + bonus
    HRA and DA are percentages of the base salary.
    """

    def __init__(self, emp_id, name, department, base_salary,
                 hra_percent=20, da_percent=10, bonus=5000):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = float(bonus)

    def employee_type(self):
        return "Full-Time"

    def calculate_salary(self):
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        super().display_info()
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        print(f"    Base: Rs. {self.base_salary:,.2f} | "
              f"HRA ({self.hra_percent}%): Rs. {hra:,.2f} | "
              f"DA ({self.da_percent}%): Rs. {da:,.2f} | "
              f"Bonus: Rs. {self.bonus:,.2f}")


class PartTimeEmployee(Employee):
    """
    Part-time employee.
    Salary = hourly_rate x hours_worked (in the month).
    base_salary is not used for pay, so it is kept as 0 by default.
    """

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked, base_salary=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def employee_type(self):
        return "Part-Time"

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"    Hourly rate: Rs. {self.hourly_rate:,.2f} | "
              f"Hours worked: {self.hours_worked:g}")


class Intern(Employee):
    """
    Intern.
    Salary = fixed stipend x attendance_factor
    attendance_factor is between 0 and 1
    (for example 0.9 means 90% attendance).
    """

    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor=1.0, base_salary=0):
        super().__init__(emp_id, name, department, base_salary)
        self.stipend = float(stipend)
        # Keep attendance factor safely between 0 and 1
        self.attendance_factor = max(0.0, min(1.0, float(attendance_factor)))

    def employee_type(self):
        return "Intern"

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print(f"    Stipend: Rs. {self.stipend:,.2f} | "
              f"Attendance factor: {self.attendance_factor:.2f} "
              f"({self.attendance_factor * 100:.0f}%)")


def generate_payroll_report(employees):
    """
    Generate the monthly payroll report.

    Polymorphism: the same calculate_salary() and display_info() calls
    behave differently depending on the actual object type in the list.
    Returns the total monthly expenditure.
    """
    print("=" * 70)
    print("University Monthly Payroll Report")
    print("=" * 70)

    total = 0.0
    # Totals per employee type, for a small summary
    totals_by_type = {}

    for employee in employees:
        salary = employee.calculate_salary()  # polymorphic call
        employee.display_info()               # polymorphic call
        print(f"    Monthly salary: Rs. {salary:,.2f}")
        print("-" * 70)
        total += salary
        kind = employee.employee_type()
        totals_by_type[kind] = totals_by_type.get(kind, 0.0) + salary

    print("Summary by employee type:")
    for kind in ["Full-Time", "Part-Time", "Intern", "Employee"]:
        if kind in totals_by_type:
            print(f"  {kind:<10}: Rs. {totals_by_type[kind]:,.2f}")

    print(f"\nTotal employees: {len(employees)}")
    print(f"Total monthly expenditure: Rs. {total:,.2f}")
    print("=" * 70)
    return total


def build_sample_employees():
    """Create a mixed list of employee objects (all three types)."""
    employees = [
        FullTimeEmployee("E101", "Dr. Sharma", "Computer Science",
                         base_salary=80000, hra_percent=20,
                         da_percent=10, bonus=10000),
        FullTimeEmployee("E102", "Prof. Verma", "Mathematics",
                         base_salary=70000, hra_percent=20,
                         da_percent=10, bonus=5000),
        PartTimeEmployee("E201", "Ms. Gupta", "Physics",
                         hourly_rate=600, hours_worked=60),
        PartTimeEmployee("E202", "Mr. Khan", "Chemistry",
                         hourly_rate=500, hours_worked=45),
        Intern("E301", "Aditya", "Computer Science",
               stipend=15000, attendance_factor=0.9),
        Intern("E302", "Sneha", "Electronics",
               stipend=12000, attendance_factor=1.0),
    ]
    return employees


def run_demo():
    """Deterministic sample run through all features."""
    print("=" * 70)
    print("Q3.2 University Employee & Payroll System - Demo")
    print("=" * 70)

    employees = build_sample_employees()

    print("\nEmployee details (display_info is overridden per type):")
    print("-" * 70)
    for employee in employees:
        employee.display_info()
    print()

    total = generate_payroll_report(employees)
    print(f"\nPayroll generated for {len(employees)} employees.")
    print(f"Total monthly expenditure: Rs. {total:,.2f}")
    print("Demo finished.")


def main():
    """Normal run: build the sample staff list and print the report."""
    employees = build_sample_employees()
    generate_payroll_report(employees)


if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        run_demo()
    else:
        main()
