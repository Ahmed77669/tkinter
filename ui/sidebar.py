import customtkinter as ctk
from styles import HEADER_FONT, BODY_FONT

class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, width=200, corner_radius=0)
        self.controller = controller
        self.pack(side="left", fill="y")
        self.pack_propagate(False) # Enforce width

        # Logo Area
        logo_label = ctk.CTkLabel(self, text="🏥 HMS", font=HEADER_FONT)
        logo_label.pack(pady=30)

        # Navigation Buttons
        self.create_nav_btn("Dashboard", "DashboardScreen")
        self.create_nav_btn("Patients", "PatientsView")
        self.create_nav_btn("Doctors", "DoctorsView")
        self.create_nav_btn("Appointments", "AppointmentsView")
        self.create_nav_btn("Billing", "BillingView")
        
        # Spacer
        ctk.CTkFrame(self, fg_color="transparent").pack(fill="both", expand=True)

        # Appearance Mode
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self, values=["System", "Light", "Dark"],
                                                               command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.pack(padx=20, pady=10)
        self.appearance_mode_optionemenu.set("System")

        # Logout
        logout_btn = ctk.CTkButton(self, text="Logout", font=BODY_FONT, fg_color="transparent", border_width=2,
                                   text_color=("gray10", "gray90"),
                                   hover_color=("gray70", "gray30"),
                                   command=lambda: self.controller.show_frame("LoginScreen"))
        logout_btn.pack(fill="x", pady=20, padx=20)

    def create_nav_btn(self, text, view_name):
        btn = ctk.CTkButton(self, text=text, font=BODY_FONT, fg_color="transparent", text_color=("gray10", "gray90"),
                            hover_color=("gray70", "gray30"), anchor="w", 
                            command=lambda: self.controller.show_view(view_name))
        btn.pack(fill="x", pady=2, padx=10)

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)
