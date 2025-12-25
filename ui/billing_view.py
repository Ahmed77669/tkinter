import tkinter as tk
from tkinter import ttk
from styles import COLORS, HEADER_FONT, BODY_FONT

class BillingView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["primary"])
        
        # Header
        header_frame = tk.Frame(self, bg=COLORS["primary"])
        header_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(header_frame, text="Billing & Invoices", font=HEADER_FONT, bg=COLORS["primary"], fg=COLORS["text"]).pack(side="left")
        
        add_btn = tk.Button(header_frame, text="+ New Invoice", font=BODY_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                            relief=tk.FLAT, cursor="hand2")
        add_btn.pack(side="right")
        
        # Filters
        filter_frame = tk.Frame(self, bg=COLORS["primary"])
        filter_frame.pack(fill="x", pady=(0, 10))
        tk.Button(filter_frame, text="All", bg=COLORS["accent"], fg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)
        tk.Button(filter_frame, text="Unpaid", bg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)
        tk.Button(filter_frame, text="Paid", bg=COLORS["secondary"], relief=tk.FLAT).pack(side="left", padx=5)

        # Treeview (Table)
        cols = ("Invoice ID", "Patient", "Date", "Amount", "Status")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15)
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
            
        self.tree.pack(fill="both", expand=True)
        
        # Mock Data
        self.tree.insert("", "end", values=("INV-001", "John Doe", "2023-10-25", "$150.00", "Unpaid"))
        self.tree.insert("", "end", values=("INV-002", "Jane Smith", "2023-10-20", "$300.00", "Paid"))
