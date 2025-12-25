import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from styles import HEADER_FONT, BODY_FONT

class PatientsView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(header_frame, text="Patients Management", font=HEADER_FONT).pack(side="left")
        
        add_btn = ctk.CTkButton(header_frame, text="+ Add Patient", font=BODY_FONT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Search
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.pack(fill="x", pady=(0, 10))
        ctk.CTkEntry(search_frame, placeholder_text="Search Patient...", width=300).pack(side="left")
        ctk.CTkButton(search_frame, text="Search", width=100).pack(side="left", padx=10)

        # Treeview (Table)
        # Note: CTk doesn't have a Treeview yet. Using ttk.Treeview with style hacks.
        
        tree_frame = ctk.CTkFrame(self) # Container for the tree
        tree_frame.pack(fill="both", expand=True)

        cols = ("ID", "Name", "Age", "Gender", "Contact", "Diagnosis")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("001", "John Doe", "45", "Male", "555-0101", "Fever"))
        self.tree.insert("", "end", values=("002", "Jane Smith", "32", "Female", "555-0102", "Migraine"))
