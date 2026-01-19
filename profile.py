import tkinter as tk
from tkinter import messagebox
import os

class ProfilePage:
    def __init__(self, user_data):
        self.user_data = user_data
        
        self.root = tk.Tk()
        self.root.title("Profile")
        self.root.geometry("750x800")
        self.root.resizable(True, True)
        
        # Center window
        self.root.update_idletasks()
        width, height = 750, 800
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame with cream background
        main_frame = tk.Frame(self.root, bg='#FFF8DC')
        main_frame.pack(fill='both', expand=True)
        
        # White card centered
        card_frame = tk.Frame(main_frame, bg='#ffffff')
        card_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Content
        content_frame = tk.Frame(card_frame, bg='#ffffff')
        content_frame.pack(padx=60, pady=45)
        
        # Title
        tk.Label(content_frame, text="👤 My Profile", font=('Arial', 28, 'bold'),
                bg='#ffffff', fg='#2d3748').pack(pady=(0, 5))
        
        tk.Label(content_frame, text="Your Personal Information",
                font=('Arial', 11), bg='#ffffff', fg='#718096').pack(pady=(0, 25))
        
        # Avatar
        avatar_canvas = tk.Canvas(content_frame, width=100, height=100, 
                                  bg='#ffffff', highlightthickness=0)
        avatar_canvas.pack(pady=(0, 20))
        avatar_canvas.create_oval(0, 0, 100, 100, fill='#6366f1', outline='')
        
        initials = ''.join([word[0].upper() for word in self.user_data['name'].split()[:2]])
        avatar_canvas.create_text(50, 50, text=initials, 
                                 font=('Arial', 32, 'bold'), fill='white')
        
        # Info container
        info_frame = tk.Frame(content_frame, bg='#f7fafc', relief='solid', borderwidth=1)
        info_frame.pack(fill='both', pady=(0, 15))
        
        # Header
        tk.Label(info_frame, text="📋 Personal Details", font=('Arial', 14, 'bold'),
                bg='#f7fafc', fg='#2d3748').pack(pady=(15, 10))
        
        # Display user info
        self.add_info_row(info_frame, "📛 Name:", self.user_data['name'])
        self.add_separator(info_frame)
        
        self.add_info_row(info_frame, "📧 Email:", self.user_data['email'])
        self.add_separator(info_frame)
        
        self.add_info_row(info_frame, "📱 Phone:", self.user_data.get('phone', 'Not provided'))
        self.add_separator(info_frame)
        
        self.add_info_row(info_frame, "🎂 Age:", self.user_data.get('age', 'Not provided'))
        self.add_separator(info_frame)
        
        self.add_info_row(info_frame, "🏙️ City:", self.user_data.get('city', 'Not provided'))
        self.add_separator(info_frame)
        
        self.add_info_row(info_frame, "💬 Bio:", self.user_data.get('bio', 'No bio yet'))
        
        # Add some bottom padding
        tk.Label(info_frame, text="", bg='#f7fafc').pack(pady=(0, 10))
        
        # Account status section
        status_frame = tk.Frame(content_frame, bg='#e8f5e9', relief='solid', borderwidth=1)
        status_frame.pack(fill='x', pady=(0, 20))
        
        status_content = tk.Frame(status_frame, bg='#e8f5e9')
        status_content.pack(padx=20, pady=12)
        
        tk.Label(status_content, text="✅", font=('Arial', 16), bg='#e8f5e9').pack(side='left', padx=(0, 10))
        
        status_text_frame = tk.Frame(status_content, bg='#e8f5e9')
        status_text_frame.pack(side='left')
        
        tk.Label(status_text_frame, text="Account Status: Active", 
                font=('Arial', 10, 'bold'), bg='#e8f5e9', fg='#2e7d32').pack(anchor='w')
        tk.Label(status_text_frame, text="All systems operational", 
                font=('Arial', 9), bg='#e8f5e9', fg='#4a5568').pack(anchor='w')
        
        # Buttons
        button_frame = tk.Frame(content_frame, bg='#ffffff')
        button_frame.pack(fill='x')
        
        # Edit button (placeholder)
        self.edit_btn = tk.Button(button_frame, text="✏️ Edit Profile",
                                  font=('Arial', 11, 'bold'), bg='#00CC44', fg='black',
                                  relief='flat', cursor='hand2', command=self.edit_profile,
                                  borderwidth=0)
        self.edit_btn.pack(fill='x', pady=(0, 10), ipady=12)
        self.edit_btn.bind('<Enter>', lambda e: self.edit_btn.config(bg='#00AA33'))
        self.edit_btn.bind('<Leave>', lambda e: self.edit_btn.config(bg='#00CC44'))
        
        # Back button
        self.back_btn = tk.Button(button_frame, text="← Back to Home",
                                 font=('Arial', 11, 'bold'), bg='#6366f1', fg='black',
                                 relief='flat', cursor='hand2', command=self.go_home,
                                 borderwidth=0)
        self.back_btn.pack(fill='x', ipady=12)
        self.back_btn.bind('<Enter>', lambda e: self.back_btn.config(bg='#4f46e5'))
        self.back_btn.bind('<Leave>', lambda e: self.back_btn.config(bg='#6366f1'))
        
    def add_info_row(self, parent, label, value):
        row = tk.Frame(parent, bg='#f7fafc')
        row.pack(fill='x', padx=20, pady=10)
        
        label_widget = tk.Label(row, text=label, font=('Arial', 11, 'bold'),
                               bg='#f7fafc', fg='#4a5568', width=12, anchor='w')
        label_widget.pack(side='left')
        
        value_widget = tk.Label(row, text=value, font=('Arial', 11),
                               bg='#f7fafc', fg='#2d3748', anchor='w')
        value_widget.pack(side='left', padx=(10, 0))
    
    def add_separator(self, parent):
        tk.Frame(parent, bg='#e2e8f0', height=1).pack(fill='x', padx=20)
    
    def edit_profile(self):
        messagebox.showinfo("Edit Profile", "Edit profile functionality coming soon!")
    
    def go_home(self):
        self.root.destroy()
        from home import HomePage
        HomePage(self.user_data['name'], self.user_data['email'], self.user_data).run()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    sample_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "123-456-7890",
        "age": "25",
        "city": "New York",
        "bio": "Software developer and tech enthusiast"
    }
    ProfilePage(sample_data).run()
