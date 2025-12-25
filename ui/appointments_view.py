import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from styles import HEADER_FONT, BODY_FONT

class AppointmentsView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(header_frame, text="Appointments", font=HEADER_FONT).pack(side="left")
        
        add_btn = ctk.CTkButton(header_frame, text="+ New Appointment", font=BODY_FONT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Filters  (Using Segmented Button for modern look)
        self.filter_var = ctk.StringVar(value="Today")
        filter_seg = ctk.CTkSegmentedButton(self, values=["Today", "Upcoming", "Past"], 
                                            variable=self.filter_var)
        filter_seg.pack(anchor="w", pady=(0, 10))

        # Treeview (Table)
        tree_frame = ctk.CTkFrame(self) 
        tree_frame.pack(fill="both", expand=True)

        cols = ("ID", "Patient", "Doctor", "Date", "Time", "Status")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("A01", "John Doe", "Dr. House", "2023-10-27", "10:00 AM", "Confirmed"))
        self.tree.insert("", "end", values=("A02", "Jane Smith", "Dr. Wilson", "2023-10-27", "11:30 AM", "Pending"))
