"""
Employee Management System (EMS)
A simplified system to manage employee data using control structures,
functions, and object-oriented programming concepts.
"""

# Initialize dictionary with sample employee data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Priya', 'age': 30, 'department': 'IT', 'salary': 60000},
    103: {'name': 'Rahul', 'age': 25, 'department': 'Finance', 'salary': 55000}
}


def add_employee():
    """
    Add a new employee to the system.
    Prompts user for employee details and validates unique employee ID.
    """
    print("\n" + "="*50)
    print("ADD NEW EMPLOYEE")
    print("="*50)
    
    try:
        # Get employee ID
        emp_id = int(input("\nEnter Employee ID: "))
        
        # Check if employee ID already exists
        if emp_id in employees:
            print(f"\n[ERROR] Employee ID {emp_id} already exists!")
            print("Please use a different Employee ID.")
            return
        
        # Get other employee details
        name = input("Enter Employee Name: ").strip()
        if not name:
            print("\n[ERROR] Name cannot be empty!")
            return
        
        age = int(input("Enter Employee Age: "))
        if age < 18 or age > 100:
            print("\n[ERROR] Please enter a valid age (18-100)!")
            return
        
        department = input("Enter Employee Department: ").strip()
        if not department:
            print("\n[ERROR] Department cannot be empty!")
            return
        
        salary = float(input("Enter Employee Salary: "))
        if salary < 0:
            print("\n[ERROR] Salary cannot be negative!")
            return
        
        # Add employee to dictionary
        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        
        print(f"\n[SUCCESS] Employee {name} (ID: {emp_id}) added successfully!")
        
    except ValueError:
        print("\n[ERROR] Please enter valid numeric values for ID, Age, and Salary!")
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")


def view_employees():
    """
    Display all employees in a formatted table structure.
    """
    print("\n" + "="*100)
    print("ALL EMPLOYEES")
    print("="*100)
    
    if not employees:
        print("\n[WARNING] No employees available.")
        return
    
    # Print table header
    print(f"\n{'ID':<10} {'Name':<20} {'Age':<10} {'Department':<20} {'Salary':<15}")
    print("-"*100)
    
    # Print employee details
    for emp_id, details in employees.items():
        print(f"{emp_id:<10} {details['name']:<20} {details['age']:<10} "
              f"{details['department']:<20} Rs.{details['salary']:<14.2f}")
    
    print("-"*100)
    print(f"\nTotal Employees: {len(employees)}")


def search_employee():
    """
    Search for an employee by their ID and display their details.
    """
    print("\n" + "="*50)
    print("SEARCH EMPLOYEE")
    print("="*50)
    
    try:
        emp_id = int(input("\nEnter Employee ID to search: "))
        
        if emp_id in employees:
            print("\n[SUCCESS] Employee Found!")
            print("-"*50)
            print(f"Employee ID  : {emp_id}")
            print(f"Name         : {employees[emp_id]['name']}")
            print(f"Age          : {employees[emp_id]['age']}")
            print(f"Department   : {employees[emp_id]['department']}")
            print(f"Salary       : Rs.{employees[emp_id]['salary']:.2f}")
            print("-"*50)
        else:
            print(f"\n[ERROR] Employee with ID {emp_id} not found.")
    
    except ValueError:
        print("\n[ERROR] Please enter a valid numeric Employee ID!")
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")


def main_menu():
    """
    Display the main menu and handle user choices.
    Continuously loops until user chooses to exit.
    """
    print("\n" + "="*50)
    print("EMPLOYEE MANAGEMENT SYSTEM")
    print("="*50)
    
    while True:
        print("\n" + "-"*50)
        print("MAIN MENU")
        print("-"*50)
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        print("-"*50)
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                add_employee()
            elif choice == '2':
                view_employees()
            elif choice == '3':
                search_employee()
            elif choice == '4':
                print("\n" + "="*50)
                print("Thank you for using Employee Management System!")
                print("Goodbye!")
                print("="*50 + "\n")
                break
            else:
                print("\n[ERROR] Invalid choice! Please enter a number between 1 and 4.")
        
        except KeyboardInterrupt:
            print("\n\n" + "="*50)
            print("Program interrupted by user.")
            print("Thank you for using Employee Management System!")
            print("="*50 + "\n")
            break
        except Exception as e:
            print(f"\n[ERROR] An unexpected error occurred: {e}")


# Entry point of the program
if __name__ == "__main__":
    main_menu()

