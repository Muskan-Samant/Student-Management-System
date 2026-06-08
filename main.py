import customtkinter as ctk
from database import init_db
from ui import StudentApp

init_db()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
app = StudentApp(root)
root.mainloop()
