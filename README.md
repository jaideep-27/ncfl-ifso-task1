# Authentication Pages

This folder contains Python GUI applications for user authentication.

## Files

- **`login.py`** - Login page with email/password authentication
- **`registration.py`** - User registration page with validation
- **`users_db.json`** - User database (JSON format)

## Features

### Login Page
- Email and password fields
- Password visibility toggle (👁 button)
- "Remember me" checkbox
- Link to create new account
- Validates credentials against user database
- Press Enter to submit

### Registration Page
- Full name, email, password, and confirm password fields
- Password visibility toggles for both password fields
- Real-time password strength indicator (Weak/Medium/Strong)
- Email format validation
- Password requirements validation:
  - Minimum 8 characters
  - At least one letter
  - At least one number
- Password confirmation matching
- Terms & Conditions acceptance checkbox
- Link back to login page

## How to Run

### Run Login Page
```bash
cd auth_pages
python login.py
```

### Run Registration Page
```bash
cd auth_pages
python registration.py
```

## Usage Flow

1. **First Time**: Run `registration.py` to create an account
2. **Returning User**: Run `login.py` to sign in
3. User data is stored in `users_db.json`

## Design

Both pages follow the same design pattern as existing GUI scripts:
- **Framework**: tkinter
- **Color Scheme**: Light gray background (#f0f0f0), colored buttons
- **Typography**: Arial font family
- **Layout**: Centered windows with proper padding
- **Icons**: Emoji icons in titles (🔐, 📝, ✅)

## Security Note

⚠️ **For Development Use Only**: This implementation uses simple base64 encoding for password storage. For production applications, use proper password hashing libraries like `bcrypt` or `argon2`.

## Requirements

- Python 3.x
- tkinter (usually comes with Python)
- No external dependencies needed
