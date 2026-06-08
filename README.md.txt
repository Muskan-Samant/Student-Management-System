# 🎓 Student Management System

A modern desktop-based **Student Management System** developed using **Python, CustomTkinter, SQLite, and NumPy**. The application provides an intuitive dashboard interface for managing student records, performing academic analysis, and viewing class statistics.

---

## 📌 Project Overview

The Student Management System is designed to simplify student record management through a graphical user interface. It allows users to add, search, update, and delete student information while automatically calculating performance metrics such as average marks, grades, and class statistics.

The project follows a modular architecture and uses SQLite for persistent data storage, making it suitable for learning database integration and GUI development in Python.

---

## ✨ Features

### Student Management
- Add new student records
- Update existing student information
- Delete student records
- Search students by roll number

### Academic Analysis
- Automatic average marks calculation
- Maximum and minimum marks analysis
- Grade generation based on performance
- Student performance tracking

### Dashboard
- Total number of students
- Class average marks
- Top-performing student
- Class statistics overview

### Database Management
- SQLite database integration
- Automatic database creation
- Persistent data storage
- Efficient record retrieval

### User Interface
- Modern dashboard design using CustomTkinter
- Sidebar navigation panel
- Interactive data table (Treeview)
- Responsive and user-friendly layout

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Core Programming Language |
| CustomTkinter | Modern GUI Development |
| SQLite | Database Management |
| NumPy | Statistical Calculations |
| Tkinter ttk | Table Display (Treeview) |

---

## 📂 Project Structure

```text
StudentManagementSystem/
│
├── main.py
├── ui.py
├── database.py
├── models.py
├── analytics.py
├── utils.py
│
├── README.md
├── requirements.txt
├── .gitignore
│
└── students.db
```

---

## 📋 Module Description

### main.py
Application entry point that initializes the database and launches the GUI.

### database.py
Handles all SQLite database operations:
- Create database
- Insert records
- Update records
- Delete records
- Search records

### models.py
Contains the Student class and academic analysis logic.

### analytics.py
Generates dashboard statistics and class-level insights.

### utils.py
Contains helper functions used throughout the application.

### ui.py
Implements the graphical user interface and user interactions.

---

## 🗄️ Database Schema

### Students Table

| Column | Type | Description |
|----------|----------|-------------|
| roll | INTEGER | Primary Key |
| name | TEXT | Student Name |
| marks | TEXT | Comma-separated Marks |

---

## 🎯 Grade Calculation

| Average Marks | Grade |
|--------------|--------|
| 90 and above | A+ |
| 75 – 89 | A |
| 60 – 74 | B |
| 40 – 59 | C |
| Below 40 | F |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/StudentManagementSystem.git
cd StudentManagementSystem
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

---

## 📦 Requirements

```text
customtkinter
numpy
```

Install manually:

```bash
pip install customtkinter numpy
```

---

## 🚀 Future Enhancements

- Login and Authentication System
- Student Report Card Generation (PDF)
- Data Export to CSV/Excel
- Graphical Analytics Dashboard
- Attendance Management
- Subject-wise Marks Management
- Dark/Light Theme Toggle
- Advanced Search Filters
- Rank Calculation System
- Database Backup and Restore

---

## 🎓 Learning Outcomes

This project demonstrates:

- Object-Oriented Programming (OOP)
- GUI Development using CustomTkinter
- SQLite Database Integration
- CRUD Operations
- Modular Software Design
- Data Analysis using NumPy
- File and Database Management
- Desktop Application Development

---

## 📸 Screenshots

Add screenshots of the application interface here.

Example:

```text
screenshots/
├── dashboard.png
├── add_student.png
├── statistics.png
```

---

## 👩‍💻 Author

**Muskan Samant**

Student Management System Project developed for learning Python GUI development, database management, and software engineering concepts.

---

## 📄 License

This project is developed for educational and learning purposes.
