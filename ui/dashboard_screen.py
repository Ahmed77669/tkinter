import tkinter as tk
from styles import COLORS
from ui.sidebar import Sidebar
from ui.patients_view import PatientsView
from ui.doctors_view import DoctorsView
from ui.appointments_view import AppointmentsView
from ui.billing_view import BillingView

class DashboardScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=COLORS["primary"])
        self.controller = controller
        
        # Dashboard Layout: Sidebar (Left) + Content (Right)
        # Sidebar
        self.sidebar = Sidebar(self, controller)
        
        # Content Area
        self.content_area = tk.Frame(self, bg=COLORS["primary"])
        self.content_area.pack(side="right", fill="both", expand=True)
        
        # Store views cache
        self.views = {}
        self.current_view = None
        
        self.show_welcome()

    def show_welcome(self):
        self.clear_content()
        self.current_view = tk.Frame(self.content_area, bg=COLORS["primary"])
        self.current_view.pack(fill="both", expand=True, padx=20, pady=20)
        
        tk.Label(self.current_view, text="Welcome to the Dashboard", font=("Helvetica", 24), 
                 bg=COLORS["primary"], fg=COLORS["text"]).pack(pady=20)
        
        tk.Label(self.current_view, text="Select an option from the sidebar to get started.", 
                 font=("Helvetica", 14), bg=COLORS["primary"], fg=COLORS["text_light"]).pack()

    def show_view(self, view_class_name):
        self.clear_content()
        
        # Map class names to classes
        view_mapping = {
            "PatientsView": PatientsView,
            "DoctorsView": DoctorsView,
            "AppointmentsView": AppointmentsView,
            "BillingView": BillingView
        }
        
        ViewClass = view_mapping.get(view_class_name)
        
        if ViewClass:
            self.current_view = ViewClass(self.content_area)
            self.current_view.pack(fill="both", expand=True, padx=20, pady=20)
        else:
            # Fallback for NotImplemented views
            self.current_view = tk.Frame(self.content_area, bg=COLORS["primary"])
            self.current_view.pack(fill="both", expand=True, padx=20, pady=20)
            tk.Label(self.current_view, text=f"{view_class_name} is under construction.", 
                     font=("Helvetica", 18), bg=COLORS["primary"], fg=COLORS["text"]).pack(pady=20)

    def clear_content(self):
        if self.current_view:
            self.current_view.destroy()
            self.current_view = None
