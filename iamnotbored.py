import tkinter as tk

# Function to calculate interest
def calculate():
    # Get values from entry boxes
    principal = float(principal_entry.get())
    rate = float(rate_entry.get())
    time = float(time_entry.get())

    # Simple Interest Formula
    simple_interest = (principal * rate * time) / 100

    # Compound Interest Formula
    amount = principal * (1 + rate / 100) ** time
    compound_interest = amount - principal

    # Show results
    result_label.config(
        text=f"Simple Interest = {simple_interest:.2f}\n"
             f"Compound Interest = {compound_interest:.2f}"
    )

# Main window
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x300")

# Labels and Entry Boxes
tk.Label(root, text="Principal Amount").pack(pady=5)
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Rate of Interest").pack(pady=5)
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Label(root, text="Time Period").pack(pady=5)
time_entry = tk.Entry(root)
time_entry.pack()

# Calculate Button
calculate_button = tk.Button(root, text="Calculate", command=calculate)
calculate_button.pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Run window
root.mainloop()