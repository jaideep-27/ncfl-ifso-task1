import tkinter as tk
from tkinter import ttk, messagebox
import json
import base64
import os

class LoginApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Login")
        self.root.geometry("500x680")
        # Allow resizing
        self.root.resizable(True, True)
        
        # Center the window
        self.root.update_idletasks()
        width = 500
        height = 680
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        # Password visibility flag
        self.password_visible = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Create main frame with cream background
        main_frame = tk.Frame(self.root, bg='#FFF8DC')
        main_frame.pack(fill='both', expand=True)
        
        # Create white card frame on cream background
        card_frame = tk.Frame(main_frame, bg='#ffffff')
        card_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Content inside card
        content_frame = tk.Frame(card_frame, bg='#ffffff')
        content_frame.pack(padx=50, pady=40)
        
        # Icon
        icon_label = tk.Label(content_frame, text="🔐", font=('Arial', 45), bg='#ffffff')
        icon_label.pack(pady=(0, 10))
        
        # Title
        title_label = tk.Label(content_frame, text="Welcome Back", 
                              font=('Arial', 26, 'bold'), bg='#ffffff', fg='#2d3748')
        title_label.pack(pady=(0, 5))
        
        # Subtitle
        subtitle_label = tk.Label(content_frame, text="Please login to continue",
                                 font=('Arial', 11), bg='#ffffff', fg='#718096')
        subtitle_label.pack(pady=(0, 25))
        
        # Email
        email_label = tk.Label(content_frame, text="Email Address",
                              font=('Arial', 10, 'bold'), bg='#ffffff', fg='#4a5568', anchor='w')
        email_label.pack(fill='x', pady=(0, 5))
        
        self.email_entry = tk.Entry(content_frame, font=('Arial', 11), bg='#f7fafc',
                                   fg='#2d3748', relief='solid', borderwidth=2,
                                   highlightthickness=0, insertbackground='#667eea', width=30)
        self.email_entry.pack(fill='x', pady=(0, 15), ipady=10)
        self.email_entry.bind('<FocusIn>', lambda e: self.on_entry_focus(self.email_entry, True))
        self.email_entry.bind('<FocusOut>', lambda e: self.on_entry_focus(self.email_entry, False))
        
        # Password
        password_label = tk.Label(content_frame, text="Password",
                                 font=('Arial', 10, 'bold'), bg='#ffffff', fg='#4a5568', anchor='w')
        password_label.pack(fill='x', pady=(0, 5))
        
        password_container = tk.Frame(content_frame, bg='#ffffff')
        password_container.pack(fill='x', pady=(0, 12))
        
        self.password_entry = tk.Entry(password_container, font=('Arial', 11), bg='#f7fafc',
                                      fg='#2d3748', relief='solid', borderwidth=2, show='●',
                                      highlightthickness=0, insertbackground='#667eea')
        self.password_entry.pack(side='left', fill='x', expand=True, ipady=10)
        self.password_entry.bind('<FocusIn>', lambda e: self.on_entry_focus(self.password_entry, True))
        self.password_entry.bind('<FocusOut>', lambda e: self.on_entry_focus(self.password_entry, False))
        
        self.password_toggle_btn = tk.Button(password_container, text="👁", font=('Arial', 10),
                                            bg='#edf2f7', fg='#4a5568', relief='solid',
                                            borderwidth=2, cursor='hand2',
                                            command=self.toggle_password_visibility, width=3)
        self.password_toggle_btn.pack(side='left', padx=(5, 0), ipady=10)
        self.password_toggle_btn.bind('<Enter>', lambda e: self.password_toggle_btn.config(bg='#e2e8f0'))
        self.password_toggle_btn.bind('<Leave>', lambda e: self.password_toggle_btn.config(bg='#edf2f7'))
        
        # Remember me
        self.remember_var = tk.BooleanVar()
        remember_check = tk.Checkbutton(content_frame, text="Remember me",
                                       variable=self.remember_var, font=('Arial', 9),
                                       bg='#ffffff', fg='#4a5568',
                                       activebackground='#ffffff', cursor='hand2',
                                       selectcolor='#ffffff')
        remember_check.pack(anchor='w', pady=(0, 18))
        
        # Login button - bright blue
        self.login_btn = tk.Button(content_frame, text="Login",
                                  font=('Arial', 12, 'bold'), bg='#0066FF', fg='black',
                                  relief='flat', cursor='hand2', command=self.login_user,
                                  borderwidth=0, activebackground='#0052CC')
        self.login_btn.pack(fill='x', pady=(0, 12), ipady=12)
        self.login_btn.bind('<Enter>', lambda e: self.login_btn.config(bg='#0052CC'))
        self.login_btn.bind('<Leave>', lambda e: self.login_btn.config(bg='#0066FF'))
        
        # Bind Enter key
        self.root.bind('<Return>', lambda event: self.login_user())
        
        # Divider
        divider_frame = tk.Frame(content_frame, bg='#ffffff')
        divider_frame.pack(fill='x', pady=(0, 12))
        
        tk.Frame(divider_frame, bg='#e2e8f0', height=1).pack(side='left', fill='x', expand=True)
        tk.Label(divider_frame, text=" or ", font=('Arial', 9),
                bg='#ffffff', fg='#a0aec0').pack(side='left', padx=8)
        tk.Frame(divider_frame, bg='#e2e8f0', height=1).pack(side='left', fill='x', expand=True)
        
        # Create account button - bright green
        self.create_account_btn = tk.Button(content_frame, text="Create New Account",
                                           font=('Arial', 11, 'bold'), bg='#00CC44', fg='black',
                                           relief='flat', cursor='hand2',
                                           command=self.open_registration, borderwidth=0)
        self.create_account_btn.pack(fill='x', ipady=11)
        self.create_account_btn.bind('<Enter>', lambda e: self.create_account_btn.config(bg='#00AA33'))
        self.create_account_btn.bind('<Leave>', lambda e: self.create_account_btn.config(bg='#00CC44'))
        
    def create_gradient(self, canvas, color1, color2, width, height):
        """Create a gradient background"""
        r1, g1, b1 = self.hex_to_rgb(color1)
        r2, g2, b2 = self.hex_to_rgb(color2)
        
        for i in range(height):
            r = int(r1 + (r2 - r1) * i / height)
            g = int(g1 + (g2 - g1) * i / height)
            b = int(b1 + (b2 - b1) * i / height)
            color = f'#{r:02x}{g:02x}{b:02x}'
            canvas.create_line(0, i, width, i, fill=color)
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def on_entry_focus(self, entry, focused):
        if focused:
            entry.config(borderwidth=2, relief='solid', bg='#ffffff')
        else:
            entry.config(borderwidth=2, relief='solid', bg='#f7fafc')
    
    def toggle_password_visibility(self):
        self.password_visible = not self.password_visible
        self.password_entry.config(show='' if self.password_visible else '●')
    
    def login_user(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        
        if not email:
            messagebox.showerror("Validation Error", "Please enter your email.")
            return
        
        if not password:
            messagebox.showerror("Validation Error", "Please enter your password.")
            return
        
        db_path = os.path.join(os.path.dirname(__file__), 'users_db.json')
        try:
            with open(db_path, 'r') as f:
                users = json.load(f)
        except FileNotFoundError:
            messagebox.showerror("Login Error", "No users found. Please create an account first.")
            return
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Database error.")
            return
        
        user = None
        for u in users:
            if u['email'] == email:
                user = u
                break
        
        if not user:
            messagebox.showerror("Login Error", "Invalid email or password.")
            return
        
        try:
            decoded_password = base64.b64decode(user['password']).decode()
            if decoded_password != password:
                messagebox.showerror("Login Error", "Invalid email or password.")
                return
        except Exception:
            messagebox.showerror("Error", "Authentication error.")
            return
        
        self.root.destroy()
        from home import HomePage
        app = HomePage(user['name'], user['email'], user)
        app.run()
    
    def open_registration(self):
        self.root.destroy()
        from registration import RegistrationApp
        app = RegistrationApp()
        app.run()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = LoginApp()
    app.run()
