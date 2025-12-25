import customtkinter as ctk
from styles import TITLE_FONT, HEADER_FONT, BODY_FONT

class LoginScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="transparent") # Transparent to show window bg
        self.controller = controller
        
        # Center Content
        self.place(relx=0.5, rely=0.5, anchor="center")
        self.pack(fill="both", expand=True)

        # Main Container for Login Box
        center_frame = ctk.CTkFrame(self, corner_radius=15)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Padding wrapper inside the card
        inner_frame = ctk.CTkFrame(center_frame, fg_color="transparent")
        inner_frame.pack(padx=40, pady=40)

        # Logo/Brand
        brand_label = ctk.CTkLabel(inner_frame, text="🏥 Hospital Manager", font=TITLE_FONT, text_color=("gray10", "gray90"))
        brand_label.pack(pady=(0, 20))

        # Username
        self.username_entry = ctk.CTkEntry(inner_frame, placeholder_text="Username", width=250, font=BODY_FONT)
        self.username_entry.pack(pady=(5, 15))

        # Password
        self.password_entry = ctk.CTkEntry(inner_frame, placeholder_text="Password", width=250, show="*", font=BODY_FONT)
        self.password_entry.pack(pady=(5, 20))

        # Error Message (Hidden by default)
        self.error_label = ctk.CTkLabel(inner_frame, text="", font=BODY_FONT, text_color="red")
        self.error_label.pack(pady=(0, 10))

        # Login Button
        login_btn = ctk.CTkButton(inner_frame, text="Login", font=HEADER_FONT, width=250,
                                  command=self.handle_login, corner_radius=8)
        login_btn.pack(pady=10)

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Simple Mock Auth
        if username and password:
            self.controller.show_frame("DashboardScreen")
        else:
            self.error_label.configure(text="Please enter valid credentials")
