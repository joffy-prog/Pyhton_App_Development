
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Give the window a title
window.title("My Personal App")

# Set the window dimensions
window.geometry("600x400")

# Create a heading
heading = tk.Label(
    window,
    text="JOFFY !",
    font=("Arial", 16, "bold")
)

# Display the heading
heading.pack(pady=30)

# Create a message
message1 = tk.Label(
    window,
    text="I am learning Python Desktop Development",
    font=("Arial", 11)
)
message1.pack(pady=10)

message2 = tk.Label(
    window,
    text = "My first GUI project.",
    font=("Arial", 16, "bold")
    
    
)

message2.pack(pady=10)

# Start the application
window.mainloop()
