import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("My First GUI App") # Set the window title
root.geometry("300x200") # Set the window size (width x height)

# Create a Label widget
label = tk.Label(root, text="Hello, Tkinter!")
label.pack(pady=20) # Add padding around the label

# Create a Button widget
def on_button_click():
    label.config(text="Button clicked!") # Change the label text when button is clicked

button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack()

# Start the Tkinter event loop
# This keeps the window open and responsive to user interactions
root.mainloop()