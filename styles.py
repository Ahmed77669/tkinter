# CustomTkinter Theme Hints
# note: CustomTkinter uses its own internal theme system ("blue", "green", "dark-blue").
# We will generally rely on that, but clear definitions here help with non-native widgets (like Treeview).

# Fonts
# CTk fonts are tuples or CTkFont objects. 
TITLE_FONT = ("Roboto Medium", 24)
HEADER_FONT = ("Roboto Medium", 16)
BODY_FONT = ("Roboto", 12)
SMALL_FONT = ("Roboto", 10)

# We can still keep hex codes for Treeview styling which doesn't auto-theme
COLORS = {
    "primary": "#E3F2FD",      # Light Blue (Background) - Kept for reference/Treeview
    "secondary": "#FFFFFF",    # White (Cards/Panels)
    "accent": "#1F6AA5",       # CTk Blue approximate
    "text": "#37474F",         # Dark Gray
    "danger": "#EF5350",       
    "success": "#4CAF50"
}
