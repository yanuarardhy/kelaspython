import tkinter as tk
from tkinter import messagebox

def validate_login():
    """Validates the entered username and password."""
    username = username_entry.get()
    password = password_entry.get()

    # Simple validation: Check against a hardcoded username and password
    if username == "user123" and password == "pass123":
        messagebox.showinfo("Login Success", "Welcome, " + username + "!")
        # Here you could close the login window and open the main application window
        root.destroy()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# Create the main window
root = tk.Tk()
root.title("Login Form")
root.geometry("300x150") # Set window size

# Create and place widgets
# Username Label and Entry
username_label = tk.Label(root, text="Username:")
username_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

# Password Label and Entry
password_label = tk.Label(root, text="Password:")
password_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
password_entry = tk.Entry(root, show="*") # Hides password characters
password_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

# Login Button
login_button = tk.Button(root, text="Login", command=validate_login)
login_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

# Configure column weights to make entry fields expand
root.grid_columnconfigure(1, weight=1)

# Start the Tkinter event loop
root.mainloop()