import tkinter as tk
from styles import COLORS, HEADER_FONT, BODY_FONT

class Sidebar(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=COLORS["accent"], width=200)
        self.controller = controller
        self.pack(side="left", fill="y")
        self.pack_propagate(False) # Enforce width

        # Logo Area
        logo_label = tk.Label(self, text="🏥 HMS", font=HEADER_FONT, bg=COLORS["accent"], fg=COLORS["secondary"])
        logo_label.pack(pady=20)

        # Navigation Buttons
        self.create_nav_btn("Dashboard", "DashboardScreen")
        self.create_nav_btn("Patients", "PatientsView")
        self.create_nav_btn("Doctors", "DoctorsView")
        self.create_nav_btn("Appointments", "AppointmentsView")
        self.create_nav_btn("Billing", "BillingView")
        
        # Spacer
        tk.Frame(self, bg=COLORS["accent"]).pack(fill="both", expand=True)

        # Logout
        logout_btn = tk.Button(self, text="Logout", font=BODY_FONT, bg=COLORS["danger"], fg=COLORS["secondary"],
                               activebackground=COLORS["warning"], relief=tk.FLAT, cursor="hand2",
                               command=lambda: self.controller.show_frame("LoginScreen"))
        logout_btn.pack(fill="x", pady=10, padx=10)

    def create_nav_btn(self, text, view_name):
        btn = tk.Button(self, text=text, font=BODY_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                        activebackground=COLORS["primary"], activeforeground=COLORS["accent"],
                        relief=tk.FLAT, cursor="hand2", anchor="w", padx=20,
                        command=lambda: self.controller.show_view(view_name))
        btn.pack(fill="x", pady=2)
