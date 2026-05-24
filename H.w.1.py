import tkinter as tk
from tkinter import messagebox

def calculate_product():
    try:
        # Get values from entry fields
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        # Show result in a message box
        messagebox.showinfo("Result", f"The product is: {product}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create main window
root = tk.Tk()
root.title("Product Calculator")

# Labels and entry fields
label1 = tk.Label(root, text="Enter first number:")
label1.pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack(pady=5)

label2 = tk.Label(root, text="Enter second number:")
label2.pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack(pady=5)

# Button to calculate product
calc_button = tk.Button(root, text="Calculate Product", command=calculate_product)
calc_button.pack(pady=10)

# Run the application
root.mainloop()