import tkinter as tk
from tkinter import ttk, messagebox
import json
import re
import base64
import os

class RegistrationApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Registration")
        self.root.geometry("850x700")
        self.root.resizable(True, True)
        
        # Center the window
        self.root.update_idletasks()
        width = 850
        height = 700
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.password_visible = False
        self.confirm_password_visible = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Container for canvas and scrollbar with cream background
        container = tk.Frame(self.root, bg='#FFF8DC')
        container.pack(fill='both', expand=True)
        
        # Create scrollbar
        scrollbar = tk.Scrollbar(container, orient='vertical')
        scrollbar.pack(side='right', fill='y')
        
        # Create canvas with cream background
        self.canvas = tk.Canvas(container, highlightthickness=0, yscrollcommand=scrollbar.set, bg='#FFF8DC')
        self.canvas.pack(side='left', fill='both', expand=True)
        
        # Configure scrollbar
        scrollbar.config(command=self.canvas.yview)
        
        # Create scrollable frame on cream background
        scroll_frame = tk.Frame(self.canvas, bg='#FFF8DC')
        scroll_window = self.canvas.create_window(425, 0, window=scroll_frame, anchor='n')
        
        # White card
        card_frame = tk.Frame(scroll_frame, bg='#ffffff')
        card_frame.pack(padx=50, pady=50)
        
        # Content
        content_frame = tk.Frame(card_frame, bg='#ffffff')
        content_frame.pack(padx=45, pady=35)
        
        # Icon & Title
        tk.Label(content_frame, text="📝", font=('Arial', 40), bg='#ffffff').pack(pady=(0, 10))
        tk.Label(content_frame, text="Create Account", font=('Arial', 24, 'bold'),
                bg='#ffffff', fg='#2d3748').pack(pady=(0, 5))
        tk.Label(content_frame, text="Join us today - Tell us about yourself",
                font=('Arial', 10), bg='#ffffff', fg='#718096').pack(pady=(0, 25))
        
        # Two-column container
        columns_frame = tk.Frame(content_frame, bg='#ffffff')
        columns_frame.pack(fill='both', pady=(0, 15))
        
        # Left column
        left_column = tk.Frame(columns_frame, bg='#ffffff')
        left_column.pack(side='left', padx=(0, 15), anchor='n', fill='both')
        
        # Right column
        right_column = tk.Frame(columns_frame, bg='#ffffff')
        right_column.pack(side='left', anchor='n', fill='both')
        
        # LEFT COLUMN FIELDS
        # Full Name
        tk.Label(left_column, text="Full Name *", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.name_entry = tk.Entry(left_column, font=('Arial', 11), bg='#f7fafc',
                                  fg='#2d3748', relief='solid', borderwidth=2,
                                  highlightthickness=0, insertbackground='#667eea', width=28)
        self.name_entry.pack(fill='x', pady=(0, 12), ipady=10)
        
        # Phone
        tk.Label(left_column, text="Phone Number", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.phone_entry = tk.Entry(left_column, font=('Arial', 11), bg='#f7fafc',
                                   fg='#2d3748', relief='solid', borderwidth=2,
                                   highlightthickness=0, insertbackground='#667eea', width=28)
        self.phone_entry.pack(fill='x', pady=(0, 12), ipady=10)
        
        # City
        tk.Label(left_column, text="City", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.city_entry = tk.Entry(left_column, font=('Arial', 11), bg='#f7fafc',
                                  fg='#2d3748', relief='solid', borderwidth=2,
                                  highlightthickness=0, insertbackground='#667eea', width=28)
        self.city_entry.pack(fill='x', pady=(0, 12), ipady=10)
        
        # Password
        tk.Label(left_column, text="Password *", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        
        password_container = tk.Frame(left_column, bg='#ffffff')
        password_container.pack(fill='x', pady=(0, 3))
        
        self.password_entry = tk.Entry(password_container, font=('Arial', 11), bg='#f7fafc',
                                      fg='#2d3748', relief='solid', borderwidth=2, show='●',
                                      highlightthickness=0, insertbackground='#667eea')
        self.password_entry.pack(side='left', fill='x', expand=True, ipady=10)
        self.password_entry.bind('<KeyRelease>', self.check_password_strength)
        
        tk.Button(password_container, text="👁", font=('Arial', 10), bg='#edf2f7',
                 fg='#4a5568', relief='solid', borderwidth=2, cursor='hand2',
                 command=self.toggle_password_visibility, width=3).pack(side='left', padx=(5, 0), ipady=10)
        
        # Password strength
        self.password_strength_frame = tk.Frame(left_column, bg='#ffffff', height=20)
        self.password_strength_frame.pack(fill='x', pady=(3, 12))
        self.password_strength_frame.pack_propagate(False)
        
        self.password_strength_label = tk.Label(self.password_strength_frame, text="",
                                               font=('Arial', 8, 'bold'), bg='#ffffff', fg='#718096')
        self.password_strength_label.pack(side='left', anchor='w')
        
        # RIGHT COLUMN FIELDS
        # Email
        tk.Label(right_column, text="Email Address *", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.email_entry = tk.Entry(right_column, font=('Arial', 11), bg='#f7fafc',
                                   fg='#2d3748', relief='solid', borderwidth=2,
                                   highlightthickness=0, insertbackground='#667eea', width=28)
        self.email_entry.pack(fill='x', pady=(0, 12), ipady=10)
        
        # Age
        tk.Label(right_column, text="Age", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.age_entry = tk.Entry(right_column, font=('Arial', 11), bg='#f7fafc',
                                 fg='#2d3748', relief='solid', borderwidth=2,
                                 highlightthickness=0, insertbackground='#667eea', width=28)
        self.age_entry.pack(fill='x', pady=(0, 12), ipady=10)
        
        # Bio
        tk.Label(right_column, text="Bio/About You", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        self.bio_text = tk.Entry(right_column, font=('Arial', 11), bg='#f7fafc',
                                 fg='#2d3748', relief='solid', borderwidth=2,
                                 highlightthickness=0, insertbackground='#667eea', width=28)
        self.bio_text.pack(fill='x', pady=(0, 12), ipady=10)
        
        # Confirm Password
        tk.Label(right_column, text="Confirm Password *", font=('Arial', 9, 'bold'),
                bg='#ffffff', fg='#4a5568', anchor='w').pack(fill='x', pady=(0, 4))
        
        confirm_container = tk.Frame(right_column, bg='#ffffff')
        confirm_container.pack(fill='x', pady=(0, 12))
        
        self.confirm_password_entry = tk.Entry(confirm_container, font=('Arial', 11),
                                              bg='#f7fafc', fg='#2d3748', relief='solid',
                                              borderwidth=2, show='●', highlightthickness=0,
                                              insertbackground='#667eea')
        self.confirm_password_entry.pack(side='left', fill='x', expand=True, ipady=10)
        
        tk.Button(confirm_container, text="👁", font=('Arial', 10), bg='#edf2f7',
                 fg='#4a5568', relief='solid', borderwidth=2, cursor='hand2',
                 command=self.toggle_confirm_password_visibility, width=3).pack(side='left', padx=(5, 0), ipady=10)
        
        # Terms (full width below columns)
        self.terms_var = tk.BooleanVar()
        tk.Checkbutton(content_frame, text="I agree to the Terms & Conditions *",
                      variable=self.terms_var, font=('Arial', 9), bg='#ffffff',
                      fg='#4a5568', activebackground='#ffffff', cursor='hand2',
                      selectcolor='#ffffff').pack(anchor='w', pady=(0, 18))
        
        # Register button
        self.register_btn = tk.Button(content_frame, text="Create Account",
                                     font=('Arial', 12, 'bold'), bg='#00CC44', fg='black',
                                     relief='flat', cursor='hand2', command=self.register_user,
                                     borderwidth=0)
        self.register_btn.pack(fill='x', pady=(0, 10), ipady=12)
        self.register_btn.bind('<Enter>', lambda e: self.register_btn.config(bg='#00AA33'))
        self.register_btn.bind('<Leave>', lambda e: self.register_btn.config(bg='#00CC44'))
        
        # Back button
        self.login_btn = tk.Button(content_frame, text="← Back to Login",
                                  font=('Arial', 10), bg='#edf2f7', fg='#4a5568',
                                  relief='flat', cursor='hand2', command=self.open_login,
                                  borderwidth=0)
        self.login_btn.pack(fill='x', ipady=10)
        self.login_btn.bind('<Enter>', lambda e: self.login_btn.config(bg='#e2e8f0'))
        self.login_btn.bind('<Leave>', lambda e: self.login_btn.config(bg='#edf2f7'))
        
        # Configure scrolling
        def on_configure(event):
            self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        
        scroll_frame.bind('<Configure>', on_configure)
        
        # Bind mousewheel
        def on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.canvas.bind_all("<MouseWheel>", on_mousewheel)
        
    def create_gradient(self, canvas, color1, color2):
        width = canvas.winfo_width()
        height = canvas.winfo_height()
        r1, g1, b1 = self.hex_to_rgb(color1)
        r2, g2, b2 = self.hex_to_rgb(color2)
        for i in range(height):
            r = int(r1 + (r2 - r1) * i / height)
            g = int(g1 + (g2 - g1) * i / height)
            b = int(b1 + (b2 - b1) * i / height)
            canvas.create_line(0, i, width, i, fill=f'#{r:02x}{g:02x}{b:02x}')
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def toggle_password_visibility(self):
        self.password_visible = not self.password_visible
        self.password_entry.config(show='' if self.password_visible else '●')
    
    def toggle_confirm_password_visibility(self):
        self.confirm_password_visible = not self.confirm_password_visible
        self.confirm_password_entry.config(show='' if self.confirm_password_visible else '●')
    
    def check_password_strength(self, event=None):
        password = self.password_entry.get()
        
        for widget in self.password_strength_frame.winfo_children():
            if widget != self.password_strength_label:
                widget.destroy()
        
        if not password:
            self.password_strength_label.config(text="")
            return
        
        has_length = len(password) >= 8
        has_letter = re.search(r'[a-zA-Z]', password) is not None
        has_number = re.search(r'\d', password) is not None
        has_special = re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None
        
        strength_count = sum([has_length, has_letter, has_number, has_special])
        
        if strength_count >= 4:
            badge_text, badge_bg = "Strong", '#48bb78'
        elif strength_count >= 3:
            badge_text, badge_bg = "Medium", '#ecc94b'
        else:
            badge_text, badge_bg = "Weak", '#fc8181'
        
        tk.Label(self.password_strength_frame, text=badge_text, font=('Arial', 8, 'bold'),
                bg=badge_bg, fg='white', padx=8, pady=2).pack(side='left', anchor='w')
    
    def validate_email(self, email):
        return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None
    
    def validate_password(self, password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not re.search(r'[a-zA-Z]', password):
            return False, "Password must contain at least one letter"
        if not re.search(r'\d', password):
            return False, "Password must contain at least one number"
        return True, ""
    
    def register_user(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        age = self.age_entry.get().strip()
        city = self.city_entry.get().strip()
        bio = self.bio_text.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        
        if not name:
            messagebox.showerror("Validation Error", "Please enter your full name.")
            return
        if not email:
            messagebox.showerror("Validation Error", "Please enter your email.")
            return
        if not self.validate_email(email):
            messagebox.showerror("Validation Error", "Please enter a valid email address.")
            return
        if not password:
            messagebox.showerror("Validation Error", "Please enter a password.")
            return
        
        is_valid, error_msg = self.validate_password(password)
        if not is_valid:
            messagebox.showerror("Validation Error", error_msg)
            return
        
        if password != confirm_password:
            messagebox.showerror("Validation Error", "Passwords do not match.")
            return
        if not self.terms_var.get():
            messagebox.showerror("Validation Error", "Please accept the Terms & Conditions.")
            return
        
        db_path = os.path.join(os.path.dirname(__file__), 'users_db.json')
        try:
            with open(db_path, 'r') as f:
                users = json.load(f)
        except FileNotFoundError:
            users = []
        
        if any(user['email'] == email for user in users):
            messagebox.showerror("Registration Error", "An account with this email already exists.")
            return
        
        users.append({
            "name": name,
            "email": email,
            "phone": phone if phone else "Not provided",
            "age": age if age else "Not provided",
            "city": city if city else "Not provided",
            "bio": bio if bio else "No bio yet",
            "password": base64.b64encode(password.encode()).decode()
        })
        
        try:
            with open(db_path, 'w') as f:
                json.dump(users, f, indent=2)
            messagebox.showinfo("Success", f"Account created successfully!\n\nWelcome, {name}!")
            self.open_login()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save user data: {str(e)}")
    
    def open_login(self):
        self.root.destroy()
        from login import LoginApp
        LoginApp().run()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = RegistrationApp()
    app.run()
