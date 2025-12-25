import tkinter as tk
from styles import COLORS, TITLE_FONT, HEADER_FONT, BODY_FONT

class LoginScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=COLORS["primary"])
        self.controller = controller
        
        # Center Content
        self.place(relx=0.5, rely=0.5, anchor="center")
        self.pack(fill="both", expand=True)

        # Main Container for Login Box - centering it
        center_frame = tk.Frame(self, bg=COLORS["secondary"], padx=40, pady=40, relief=tk.RAISED, borderwidth=1)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Logo/Brand
        brand_label = tk.Label(center_frame, text="🏥 Hospital Manager", font=TITLE_FONT, 
                               bg=COLORS["secondary"], fg=COLORS["accent"])
        brand_label.pack(pady=(0, 20))

        # Username
        tk.Label(center_frame, text="Username", font=BODY_FONT, bg=COLORS["secondary"], fg=COLORS["text"]).pack(anchor="w")
        self.username_entry = tk.Entry(center_frame, font=BODY_FONT, width=30)
        self.username_entry.pack(pady=(5, 15))

        # Password
        tk.Label(center_frame, text="Password", font=BODY_FONT, bg=COLORS["secondary"], fg=COLORS["text"]).pack(anchor="w")
        self.password_entry = tk.Entry(center_frame, font=BODY_FONT, width=30, show="*")
        self.password_entry.pack(pady=(5, 20))

        # Error Message (Hidden by default)
        self.error_label = tk.Label(center_frame, text="", font=BODY_FONT, bg=COLORS["secondary"], fg=COLORS["danger"])
        self.error_label.pack(pady=(0, 10))

        # Login Button
        login_btn = tk.Button(center_frame, text="Login", font=HEADER_FONT, bg=COLORS["accent"], fg=COLORS["secondary"],
                              activebackground=COLORS["primary"], activeforeground=COLORS["accent"],
                              width=20, command=self.handle_login, relief=tk.FLAT, cursor="hand2")
        login_btn.pack(pady=10)

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Simple Mock Auth
        if username and password:
            self.controller.show_frame("DashboardScreen")
        else:
            self.error_label.config(text="Please enter valid credentials")
