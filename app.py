import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

# Main Window
root = tk.Tk()

root.title("CSV to Excel Converter")
root.geometry("600x400")
root.config(bg="#f0f0f0")

# Variables
csv_file_path = ""
excel_file_path = ""

# Select CSV File
def select_csv():

    global csv_file_path

    csv_file_path = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv")]
    )

    csv_label.config(text=csv_file_path)

# Select Excel Save Location
def select_excel():

    global excel_file_path

    excel_file_path = filedialog.asksaveasfilename(
        title="Save Excel File",
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    excel_label.config(text=excel_file_path)

# Convert Function
def convert_file():

    try:

        # Read CSV File
        df = pd.read_csv(csv_file_path)

        # Handle Missing Values
        df.fillna({
            'age': 0,
            'name': 'Unknown'
        }, inplace=True)

        # Format Names
        if 'name' in df.columns:
            df['name'] = df['name'].str.title()

        # Convert Date Column
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(
                df['date'],
                errors='coerce'
            )

        # Rename Columns
        df.rename(columns={
            'name': 'Name',
            'age': 'Age',
            'date': 'Date'
        }, inplace=True)

        # Export to Excel
        df.to_excel(excel_file_path, index=False)

        messagebox.showinfo(
            "Success",
            "Excel file created successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# Title
title = tk.Label(
    root,
    text="CSV to Excel Converter",
    font=("Arial", 22, "bold"),
    bg="#f0f0f0",
    fg="darkblue"
)

title.pack(pady=20)

# Select CSV Button
csv_button = tk.Button(
    root,
    text="Select CSV File",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=select_csv
)

csv_button.pack(pady=10)

# CSV Label
csv_label = tk.Label(
    root,
    text="No CSV file selected",
    bg="#f0f0f0",
    fg="black",
    wraplength=500
)

csv_label.pack()

# Select Excel Button
excel_button = tk.Button(
    root,
    text="Save Excel File",
    font=("Arial", 12),
    bg="#2196F3",
    fg="white",
    padx=10,
    pady=5,
    command=select_excel
)

excel_button.pack(pady=10)

# Excel Label
excel_label = tk.Label(
    root,
    text="No save location selected",
    bg="#f0f0f0",
    fg="black",
    wraplength=500
)

excel_label.pack()

# Convert Button
convert_button = tk.Button(
    root,
    text="Convert CSV to Excel",
    font=("Arial", 14, "bold"),
    bg="orange",
    fg="white",
    padx=20,
    pady=10,
    command=convert_file
)

convert_button.pack(pady=30)

# Run GUI
root.mainloop()