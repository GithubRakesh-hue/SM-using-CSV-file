import csv
from functools import reduce

# --- Helper Function ---
def get_data():
    """Reads the CSV file and returns a list of rows, skipping the header."""
    try:
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            next(reader, None) # Skip the header row
            return list(reader)
    except FileNotFoundError:
        print("\n[!] Error: 'data.csv' not found. Please add a student first.")
        return []

# --- 1] Add Student ---
def add_student():
    print("\n--- Add New Student ---")
    roll = input('Enter the Roll no. : ')
    name = input('Enter the Name : ')
    py = input('Enter the marks of Python  : ')
    sql = input('Enter the marks of SQL : ')
    stat = input('Enter the marks of STAT : ')
    
    # Appending to the CSV
    with open('data.csv', 'a', newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, py, sql, stat])
    print('\n[+] New Student Added Successfully...')

# --- 2] Search Student By Roll Number ---
def search_student():
    tar_roll = input('\nEnter the Roll no. you want to search : ')
    data = get_data()
    
    # USING FILTER & LAMBDA: Keep only the row where index 0 matches the target roll
    result = list(filter(lambda row: row[0] == tar_roll, data))
    
    if result:
        row = result[0]
        print(f'\nRecord Found: {row[0]} | {row[1]} | Python : {row[2]}  |  SQL : {row[3]}  |  STAT : {row[4]}')
    else:
        print('\n[-] Student not found!')

# --- 3] Calculate Percentage ---
def calculate_percentage():
    data = get_data()
    if not data: return

    # USING REDUCE: To calculate total marks
    # USING MAP & LAMBDA: To apply the calculation to every row
    # Note: Assuming marks are out of 100 per subject, so percentage is (Total / 300) * 100 = Total / 3
    calc_per = lambda row: (
        row[0], 
        row[1], 
        (reduce(lambda x, y: x + y, [int(row[2]), int(row[3]), int(row[4])]) / 3) 
    )
    
    percentages = list(map(calc_per, data))
    
    print("\n--- Student Percentages ---")
    for roll, name, per in percentages:
        print(f'{roll} : {name} --> Percentage : {per:.2f}%')

# --- 4] Show Result ---
def show_result():
    data = get_data()
    if not data: return

    # USING REDUCE, MAP & LAMBDA: Calculate total, then check if average is >= 40
    get_res = lambda row: (
        row[0], 
        row[1], 
        "PASS..." if (reduce(lambda x, y: x + y, [int(row[2]), int(row[3]), int(row[4])]) / 3) >= 40 else "FAIL!!!"
    )
    
    results = list(map(get_res, data))
    
    print("\n--- Final Results ---")
    for roll, name, res in results:
        print(f'{roll} : {name} --> {res}')

# --- 5] Calculate Average Marks ---
def calculate_average():
    data = get_data()
    if not data: return

    # USING REDUCE, MAP & LAMBDA: Exact same logic as percentage, formatted as average
    calc_avg = lambda row: (
        row[0], 
        row[1], 
        reduce(lambda x, y: x + y, [int(row[2]), int(row[3]), int(row[4])]) / 3
    )
    
    averages = list(map(calc_avg, data))
    
    print("\n--- Average Marks ---")
    for roll, name, avg in averages:
        print(f'{roll} : {name} --> Average marks : {avg:.2f}')

# --- 6] Display All Students ---
def display_all():
    data = get_data()
    if not data: return
    
    print("\n--- All Students Data ---")
    # USING MAP & LAMBDA: Formatting each row into a string and printing it
    list(map(lambda row: print(f"Roll: {row[0]} | Name: {row[1]} | Py: {row[2]} | SQL: {row[3]} | STAT: {row[4]}"), data))

# --- Main Menu Loop ---
def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Search Student By Roll Number")
        print("3. Calculate Percentage")
        print("4. Show Result")
        print("5. Calculate Average Marks")
        print("6. Display All Students")
        print("7. Exit")
        
        choice = input("Enter Your Choice: ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            search_student()
        elif choice == '3':
            calculate_percentage()
        elif choice == '4':
            show_result()
        elif choice == '5':
            calculate_average()
        elif choice == '6':
            display_all()
        elif choice == '7':
            print("\nExiting Student Management System. Goodbye!")
            break
        else:
            print("\n[!] Invalid Choice! Please enter a number between 1 and 7.")

# Execute the program
if __name__ == "__main__":
    main()
