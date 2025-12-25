import tkinter as tk
from tkinter import ttk
from styles import COLORS, HEADER_FONT, BODY_FONT

class AppointmentsView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["primary"])
        
        # Header
        header_frame = tk.Frame(self, bg=COLORS["primary"])
        header_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(header_frame, text="Appointments", font=HEADER_FONT, bg=COLORS["primary"], fg=COLORS["text"]).pack(side="left")
        
        add_btn = tk.Button(header_frame, text="+ New Appointment", font=BODY_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                            relief=tk.FLAT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Filters
        filter_frame = tk.Frame(self, bg=COLORS["primary"])
        filter_frame.pack(fill="x", pady=(0, 10))
        tk.Button(filter_frame, text="Today", bg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)
        tk.Button(filter_frame, text="Upcoming", bg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)

        # Treeview (Table)
        cols = ("ID", "Patient", "Doctor", "Date", "Time", "Status")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15)
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("A01", "John Doe", "Dr. House", "2023-10-27", "10:00 AM", "Confirmed"))
        self.tree.insert("", "end", values=("A02", "Jane Smith", "Dr. Wilson", "2023-10-27", "11:30 AM", "Pending"))
