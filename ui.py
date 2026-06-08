import customtkinter as ctk
from tkinter import ttk, messagebox

from database import *
from models import Student
from utils import parse_marks
from analytics import get_stats


# -----------------------------
# MAIN APP
# -----------------------------
class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management Dashboard")
        self.root.geometry("1100x650")

        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        self.setup_sidebar()
        self.setup_main_area()
        self.setup_dashboard_cards()
        self.setup_table()

        self.load_table()

    # -----------------------------
    # SIDEBAR
    # -----------------------------
    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self.root, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        ctk.CTkLabel(
            self.sidebar,
            text="SCHOOL SYS",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=20)

        ctk.CTkButton(self.sidebar, text="➕ Add Student", command=self.add_student).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(self.sidebar, text="🔍 Search", command=self.search_student).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(self.sidebar, text="📊 Refresh", command=self.load_table).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(self.sidebar, text="📈 Stats", command=self.show_stats).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(self.sidebar, text="🗑 Delete", command=self.delete_student).pack(pady=10, fill="x", padx=10)

    # -----------------------------
    # MAIN AREA
    # -----------------------------
    def setup_main_area(self):
        self.main = ctk.CTkFrame(self.root)
        self.main.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.main.grid_rowconfigure(2, weight=1)
        self.main.grid_columnconfigure(0, weight=1)

        # Input Section
        self.input_frame = ctk.CTkFrame(self.main, corner_radius=15)
        self.input_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        self.name_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Name")
        self.name_entry.grid(row=0, column=0, padx=10, pady=10)

        self.roll_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Roll No")
        self.roll_entry.grid(row=0, column=1, padx=10, pady=10)

        self.marks_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Marks (space separated)")
        self.marks_entry.grid(row=0, column=2, padx=10, pady=10)

    # -----------------------------
    # DASHBOARD CARDS
    # -----------------------------
    def setup_dashboard_cards(self):
        self.card_frame = ctk.CTkFrame(self.main, corner_radius=15)
        self.card_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)

        self.total_label = ctk.CTkLabel(self.card_frame, text="Total: 0", font=("Segoe UI", 14, "bold"))
        self.total_label.pack(side="left", padx=20, pady=10)

        self.avg_label = ctk.CTkLabel(self.card_frame, text="Class Avg: 0", font=("Segoe UI", 14, "bold"))
        self.avg_label.pack(side="left", padx=20)

        self.topper_label = ctk.CTkLabel(self.card_frame, text="Topper: -", font=("Segoe UI", 14, "bold"))
        self.topper_label.pack(side="left", padx=20)

    # -----------------------------
    # TABLE (TREEVIEW)
    # -----------------------------
    def setup_table(self):
        table_frame = ctk.CTkFrame(self.main)
        table_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)

        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
                        background="#1e1e2e",
                        foreground="white",
                        rowheight=28,
                        fieldbackground="#1e1e2e")

        style.configure("Treeview.Heading",
                        font=("Segoe UI", 11, "bold"))

        self.tree = ttk.Treeview(
            table_frame,
            columns=("roll", "name", "marks", "avg", "grade"),
            show="headings"
        )

        for col in ("roll", "name", "marks", "avg", "grade"):
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True)

    # -----------------------------
    # LOAD DATA
    # -----------------------------
    def load_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        data = get_all_students()

        total = len(data)
        avgs = []

        topper = ("-", 0)

        for roll, name, marks in data:
            marks_list = list(map(int, marks.split(",")))
            student = Student(name, roll, marks_list)
            result = student.analyze()

            avgs.append(result["avg"])

            if result["avg"] > topper[1]:
                topper = (name, result["avg"])

            self.tree.insert("", "end", values=(
                roll,
                name,
                marks,
                round(result["avg"], 2),
                result["grade"]
            ))

        # Update dashboard
        if avgs:
            self.total_label.configure(text=f"Total: {total}")
            self.avg_label.configure(text=f"Class Avg: {round(sum(avgs)/len(avgs), 2)}")
            self.topper_label.configure(text=f"Topper: {topper[0]}")

    # -----------------------------
    # ADD STUDENT
    # -----------------------------
    def add_student(self):
        try:
            insert_student(
                self.name_entry.get(),
                int(self.roll_entry.get()),
                parse_marks(self.marks_entry.get())
            )
            self.load_table()
        except:
            messagebox.showerror("Error", "Invalid Input")

    # -----------------------------
    # DELETE STUDENT
    # -----------------------------
    def delete_student(self):
        try:
            roll = int(self.roll_entry.get())
            delete_student(roll)
            self.load_table()
        except:
            messagebox.showerror("Error", "Delete Failed")

    # -----------------------------
    # SEARCH STUDENT
    # -----------------------------
    def search_student(self):
        try:
            roll = int(self.roll_entry.get())
            row = get_student(roll)

            if not row:
                messagebox.showinfo("Not Found", "Student not found")
                return

            self.tree.delete(*self.tree.get_children())

            marks_list = list(map(int, row[2].split(",")))
            student = Student(row[1], row[0], marks_list)
            result = student.analyze()

            self.tree.insert("", "end", values=(
                row[0],
                row[1],
                row[2],
                result["avg"],
                result["grade"]
            ))

        except:
            messagebox.showerror("Error", "Invalid Input")

    # -----------------------------
    # STATS POPUP
    # -----------------------------
    def show_stats(self):
        stats = get_stats()

        if not stats:
            messagebox.showinfo("Stats", "No data available")
            return

        messagebox.showinfo(
            "Class Statistics",
            f"""
Total Students: {stats['total_students']}
Class Average: {stats['class_avg']:.2f}
Highest Avg: {stats['max_avg']:.2f}
Lowest Avg: {stats['min_avg']:.2f}
"""
        )