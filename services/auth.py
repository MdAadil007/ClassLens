from database.db import (
    student_check,
    teacher_check,
    create_student,
    create_teacher,
    student_login,
    teacher_login
)

# REGISTERATION
def register_student(username, name, password, confirm_password):

    username = username.strip()
    name = name.strip()

    if not username or not name or not password or not confirm_password:
        return False, "All fields are required!"

    if password != confirm_password:
        return False, "Passwords do not match!"

    if len(password) < 8:
        return False, "Password must contain at least 8 characters!"

    if len(password.encode()) > 72:
        return False, "Password is too long!"

    try:

        if student_check(username):
            return False, "Username already taken!"

        create_student(username, password, name)

        return True, "Account created successfully! Login now."

    except Exception as e:
        print("Registration error:", type(e).__name__)
        print("Error code:", getattr(e, "code", "Unknown"))
        return False, "Unable to create account! Check terminal."


def register_teacher(username, name, password, confirm_password):

    username = username.strip()
    name = name.strip()

    if not username or not name or not password or not confirm_password:
        return False, "All fields are required!"

    if password != confirm_password:
        return False, "Passwords do not match!"

    if len(password) < 8:
        return False, "Password must contain at least 8 characters!"

    if len(password.encode()) > 72:
        return False, "Password is too long!"

    try:

        if teacher_check(username):
            return False, "Username already taken!"

        create_teacher(username, password, name)

        return True, "Teacher account created successfully!"

    except Exception:
        return False, "Unable to create account!"







# LOGIN
def login_student(username, password):

    if not username.strip() or not password:
        return False, "All fields are required!", None

    try:

        student = student_login(username.strip(), password)

        if student is None:
            return False, "Invalid username or password!", None

        return True, "Login successful!", student

    except Exception:
        return False, "Unable to log in!", None

def login_teacher(username, password):

    if not username.strip() or not password:
        return False, "All fields are required!", None

    try:

        teacher = teacher_login(username.strip(), password)

        if teacher is None:
            return False, "Invalid username or password!", None

        return True, "Login successful!", teacher

    except Exception:
        return False, "Unable to log in!", None
        