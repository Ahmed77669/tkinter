import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from styles import HEADER_FONT, BODY_FONT

class BillingView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(header_frame, text="Billing & Invoices", font=HEADER_FONT).pack(side="left")
        
        add_btn = ctk.CTkButton(header_frame, text="+ New Invoice", font=BODY_FONT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Filters
        self.filter_var = ctk.StringVar(value="All")
        filter_seg = ctk.CTkSegmentedButton(self, values=["All", "Unpaid", "Paid"], 
                                            variable=self.filter_var)
        filter_seg.pack(anchor="w", pady=(0, 10))

        # Treeview (Table)
        tree_frame = ctk.CTkFrame(self) 
        tree_frame.pack(fill="both", expand=True)

        cols = ("Invoice ID", "Patient", "Date", "Amount", "Status")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("INV-001", "John Doe", "2023-10-25", "$150.00", "Unpaid"))
        self.tree.insert("", "end", values=("INV-002", "Jane Smith", "2023-10-20", "$300.00", "Paid"))
