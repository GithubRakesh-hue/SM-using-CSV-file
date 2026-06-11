# 🎓 Student Management System (CSV Based)

A lightweight, terminal-based Student Management System built entirely in Python. This project uses a `data.csv` file as a database to store, retrieve, and process student records without the need for complex external database setups. 

What makes this project special is its heavy reliance on **Functional Programming** paradigms. Instead of traditional loops, the data processing engine utilizes Python's built-in `map()`, `filter()`, `lambda` functions, and `reduce()` to handle calculations efficiently.

## ✨ Features

- **➕ Add Student:** Input new student details (Roll No, Name, Python, SQL, and STAT marks) and save them directly to the CSV.
- **🔍 Search Student:** Instantly retrieve a specific student's record using their unique Roll Number using `filter()`.
- **📊 Calculate Percentage:** Automatically calculate the percentage for all students in the database.
- **🏆 Show Results:** Evaluate pass/fail status (Average >= 40) for the entire class at once.
- **📈 Calculate Average:** Compute the exact average marks across all three subjects for every student.
- **📋 Display All:** View the complete, formatted database of all registered students in the terminal.

## 🛠️ Technologies & Concepts Used

- **Language:** Python 3.x
- **Libraries:** `csv` (for file handling), `functools` (for `reduce`)
- **Core Concepts:** - File I/O Operations (`read`, `append`)
  - Functional Programming (`map`, `filter`, `lambda`, `reduce`)
  - Error Handling (Missing file detection)

## 🚀 How to Run the Project

1. **Clone the repository** to your local machine:
   ```bash
   git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
