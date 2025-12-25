import tkinter as tk
from tkinter import ttk
from styles import COLORS, HEADER_FONT, BODY_FONT

class DoctorsView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["primary"])
        
        # Header
        header_frame = tk.Frame(self, bg=COLORS["primary"])
        header_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(header_frame, text="Doctors Management", font=HEADER_FONT, bg=COLORS["primary"], fg=COLORS["text"]).pack(side="left")
        
        add_btn = tk.Button(header_frame, text="+ Add Doctor", font=BODY_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                            relief=tk.FLAT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Search
        search_frame = tk.Frame(self, bg=COLORS["primary"])
        search_frame.pack(fill="x", pady=(0, 10))
        tk.Entry(search_frame, font=BODY_FONT, width=40).pack(side="left")
        tk.Button(search_frame, text="Search", bg=COLORS["accent"], fg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)

        # Treeview (Table)
        cols = ("ID", "Name", "Specialty", "Contact", "Availability")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15)
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("D01", "Dr. House", "Diagnostics", "555-9999", "Available"))
        self.tree.insert("", "end", values=("D02", "Dr. Wilson", "Oncology", "555-8888", "Busy"))
