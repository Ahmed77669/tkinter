import tkinter as tk
from tkinter import ttk
from styles import COLORS, HEADER_FONT, BODY_FONT

class PatientsView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["primary"])
        
        # Header
        header_frame = tk.Frame(self, bg=COLORS["primary"])
        header_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(header_frame, text="Patients Management", font=HEADER_FONT, bg=COLORS["primary"], fg=COLORS["text"]).pack(side="left")
        
        add_btn = tk.Button(header_frame, text="+ Add Patient", font=BODY_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                            relief=tk.FLAT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Search
        search_frame = tk.Frame(self, bg=COLORS["primary"])
        search_frame.pack(fill="x", pady=(0, 10))
        tk.Entry(search_frame, font=BODY_FONT, width=40).pack(side="left")
        tk.Button(search_frame, text="Search", bg=COLORS["accent"], fg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)

        # Treeview (Table)
        cols = ("ID", "Name", "Age", "Gender", "Contact", "Diagnosis")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15)
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("001", "John Doe", "45", "Male", "555-0101", "Fever"))
        self.tree.insert("", "end", values=("002", "Jane Smith", "32", "Female", "555-0102", "Migraine"))
