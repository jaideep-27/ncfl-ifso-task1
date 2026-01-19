import tkinter as tk
from tkinter import messagebox
import os
from datetime import datetime

class HomePage:
    def __init__(self, user_name, user_email, user_data=None):
        self.user_name = user_name
        self.user_email = user_email
        self.user_data = user_data or {"name": user_name, "email": user_email}
        
        self.root = tk.Tk()
        self.root.title("Home")
        self.root.geometry("700x650")
        self.root.resizable(True, True)
        
        # Center window
        self.root.update_idletasks()
        width, height = 700, 650
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame with cream background
        main_frame = tk.Frame(self.root, bg='#FFF8DC')
        main_frame.pack(fill='both', expand=True)
        
        # White card
        card_frame = tk.Frame(main_frame, bg='#ffffff')
        card_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Content
        content_frame = tk.Frame(card_frame, bg='#ffffff')
        content_frame.pack(padx=60, pady=40)
        
        # Welcome section
        tk.Label(content_frame, text="🏠", font=('Arial', 42), bg='#ffffff').pack(pady=(0, 10))
        
        # Avatar
        avatar_canvas = tk.Canvas(content_frame, width=90, height=90, 
                                  bg='#ffffff', highlightthickness=0)
        avatar_canvas.pack(pady=(0, 15))
        avatar_canvas.create_oval(0, 0, 90, 90, fill='#6366f1', outline='')
        
        initials = ''.join([word[0].upper() for word in self.user_name.split()[:2]])
        avatar_canvas.create_text(45, 45, text=initials, 
                                 font=('Arial', 30, 'bold'), fill='white')
        
        # Welcome
        tk.Label(content_frame, text=f"Welcome, {self.user_name}!",
                font=('Arial', 24, 'bold'), bg='#ffffff', fg='#2d3748').pack(pady=(0, 5))
        
        # Email
        tk.Label(content_frame, text=self.user_email,
                font=('Arial', 11), bg='#ffffff', fg='#718096').pack(pady=(0, 5))
        
        # Current time
        current_time = datetime.now().strftime("%A, %B %d, %Y • %I:%M %p")
        tk.Label(content_frame, text=f"📅 {current_time}",
                font=('Arial', 10), bg='#ffffff', fg='#a0aec0').pack(pady=(0, 20))
        
        # Quick stats container
        stats_container = tk.Frame(content_frame, bg='#ffffff')
        stats_container.pack(fill='x', pady=(0, 20))
        
        # Left stat
        left_stat = tk.Frame(stats_container, bg='#f7fafc', relief='solid', borderwidth=1)
        left_stat.pack(side='left', padx=(0, 10), fill='both', expand=True)
        
        tk.Label(left_stat, text="👤", font=('Arial', 24), bg='#f7fafc').pack(pady=(10, 5))
        tk.Label(left_stat, text="Account", font=('Arial', 10, 'bold'),
                bg='#f7fafc', fg='#4a5568').pack()
        tk.Label(left_stat, text="Active", font=('Arial', 9),
                bg='#f7fafc', fg='#48bb78').pack(pady=(2, 10))
        
        # Right stat
        right_stat = tk.Frame(stats_container, bg='#f7fafc', relief='solid', borderwidth=1)
        right_stat.pack(side='left', fill='both', expand=True)
        
        tk.Label(right_stat, text="📍", font=('Arial', 24), bg='#f7fafc').pack(pady=(10, 5))
        tk.Label(right_stat, text="Location", font=('Arial', 10, 'bold'),
                bg='#f7fafc', fg='#4a5568').pack()
        city = self.user_data.get('city', 'Not set')
        tk.Label(right_stat, text=city, font=('Arial', 9),
                bg='#f7fafc', fg='#718096').pack(pady=(2, 10))
        
        # Buttons container
        button_frame = tk.Frame(content_frame, bg='#ffffff')
        button_frame.pack(fill='x')
        
        # Profile button
        self.profile_btn = tk.Button(button_frame, text="👤 View Profile",
                                    font=('Arial', 11, 'bold'), bg='#6366f1', fg='black',
                                    relief='flat', cursor='hand2', command=self.open_profile,
                                    borderwidth=0)
        self.profile_btn.pack(fill='x', pady=(0, 10), ipady=12)
        self.profile_btn.bind('<Enter>', lambda e: self.profile_btn.config(bg='#4f46e5'))
        self.profile_btn.bind('<Leave>', lambda e: self.profile_btn.config(bg='#6366f1'))
        
        # Settings button (placeholder)
        self.settings_btn = tk.Button(button_frame, text="⚙️ Settings",
                                     font=('Arial', 11, 'bold'), bg='#718096', fg='black',
                                     relief='flat', cursor='hand2', command=self.show_settings,
                                     borderwidth=0)
        self.settings_btn.pack(fill='x', pady=(0, 10), ipady=12)
        self.settings_btn.bind('<Enter>', lambda e: self.settings_btn.config(bg='#4a5568'))
        self.settings_btn.bind('<Leave>', lambda e: self.settings_btn.config(bg='#718096'))
        
        # Logout button
        self.logout_btn = tk.Button(button_frame, text="🔓 Logout",
                                   font=('Arial', 11, 'bold'), bg='#FF3333', fg='black',
                                   relief='flat', cursor='hand2', command=self.logout,
                                   borderwidth=0)
        self.logout_btn.pack(fill='x', ipady=12)
        self.logout_btn.bind('<Enter>', lambda e: self.logout_btn.config(bg='#CC0000'))
        self.logout_btn.bind('<Leave>', lambda e: self.logout_btn.config(bg='#FF3333'))
        
    def open_profile(self):
        self.root.destroy()
        from profile import ProfilePage
        ProfilePage(self.user_data).run()
    
    def show_settings(self):
        messagebox.showinfo("Settings", "Settings functionality coming soon!")
    
    def logout(self):
        response = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if response:
            self.root.destroy()
            from login import LoginApp
            LoginApp().run()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    HomePage("John Doe", "john@example.com").run()
