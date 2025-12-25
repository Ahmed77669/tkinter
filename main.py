import tkinter as tk
from tkinter import ttk
from styles import COLORS, BODY_FONT as FONT
from ui.login_screen import LoginScreen 
from ui.dashboard_screen import DashboardScreen

class HospitalApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Hospital Management System")
        self.geometry("1100x700")
        self.configure(bg=COLORS["primary"])
        
        # Container to stack frames
        self.container = tk.Frame(self, bg=COLORS["primary"])
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Register Frames
        for F in (LoginScreen, DashboardScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginScreen")

    def show_frame(self, page_name):
        '''Show a frame for the given page name'''
        frame = self.frames.get(page_name)
        if frame:
            frame.tkraise()
            
    def show_view(self, view_name):
        '''Proxy to switch views within Dashboard'''
        # Ensure we are on Dashboard
        self.show_frame("DashboardScreen")
        dashboard = self.frames.get("DashboardScreen")
        if dashboard:
             dashboard.show_view(view_name)

if __name__ == "__main__":
    app = HospitalApp()
    app.mainloop()