"""
Advanced BMI Calculator & Tracker
- CLI version with input validation and categorization
- GUI version with Tkinter for interactive calculation
- Data persistence with CSV file storage
- History viewing and management
Formula: BMI = weight (kg) / height (m)²
"""

import tkinter as tk
from tkinter import messagebox
import sys
import csv
import os
from datetime import datetime


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate the Body Mass Index (BMI).
    
    Args:
        weight_kg (float): Weight in kilograms
        height_m (float): Height in meters
        
    Returns:
        float: The calculated BMI value
        
    Raises:
        ValueError: If weight or height is <= 0
    """
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive values.")
    return weight_kg / (height_m ** 2)


def classify_bmi(bmi_value: float) -> str:
    """
    Classify BMI value into WHO health categories.
    
    Args:
        bmi_value (float): The BMI value to classify
        
    Returns:
        str: The health category
    """
    if bmi_value < 18.5:
        return "Underweight"
    elif 18.5 <= bmi_value < 25.0:
        return "Normal Weight"
    elif 25.0 <= bmi_value < 30.0:
        return "Overweight"
    else:  # bmi_value >= 30.0
        return "Obese"


def save_history(date: str, bmi_value: float, category: str) -> None:
    """
    Save BMI calculation to history CSV file.
    
    Args:
        date (str): The date of calculation
        bmi_value (float): The calculated BMI value
        category (str): The BMI category
    """
    csv_file = "bmi_history.csv"
    
    # Check if file exists; if not, create it with headers
    file_exists = os.path.exists(csv_file)
    
    try:
        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            
            # Write header if file is new
            if not file_exists:
                writer.writerow(["Date", "BMI Value", "Category"])
            
            # Append the new entry
            writer.writerow([date, f"{bmi_value:.2f}", category])
    except IOError as e:
        print(f"Error saving to history: {e}")


def load_history() -> list:
    """
    Load all BMI history entries from CSV file.
    
    Returns:
        list: List of tuples containing (date, bmi_value, category)
    """
    csv_file = "bmi_history.csv"
    history = []
    
    if not os.path.exists(csv_file):
        return history
    
    try:
        with open(csv_file, mode='r', newline='') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header row
            for row in reader:
                if row:  # Check if row is not empty
                    history.append(tuple(row))
    except IOError as e:
        print(f"Error reading history: {e}")
    
    return history


def run_cli_calculator() -> None:
    """
    Main CLI function to prompt user for input, calculate BMI, and display results.
    Implements error handling for invalid input.
    """
    print("=" * 50)
    print("         BMI CALCULATOR")
    print("=" * 50)
    print()
    
    try:
        # Get weight input
        weight_input = input("Enter your weight in kilograms (kg): ")
        weight_kg = float(weight_input)
        
        # Get height input
        height_input = input("Enter your height in meters (m): ")
        height_m = float(height_input)
        
        # Calculate BMI
        bmi = calculate_bmi(weight_kg, height_m)
        
        # Classify BMI
        category = classify_bmi(bmi)
        
        # Display results
        print()
        print("=" * 50)
        print("            RESULTS")
        print("=" * 50)
        print(f"Weight: {weight_kg} kg")
        print(f"Height: {height_m} m")
        print(f"BMI: {bmi:.2f}")
        print(f"Category: {category}")
        print("=" * 50)
        print()
        
    except ValueError as e:
        print()
        print("❌ Error: Invalid input detected!")
        print("   Please enter numeric values for weight and height.")
        print(f"   Details: {e}")
        print()


def print_examples() -> None:
    """
    Display example BMI calculations for different categories.
    """
    examples = [
        {"weight": 50, "height": 1.75, "category": "Underweight"},
        {"weight": 70, "height": 1.75, "category": "Normal Weight"},
        {"weight": 85, "height": 1.75, "category": "Overweight"},
        {"weight": 100, "height": 1.75, "category": "Obese"},
    ]
    
    print()
    print("=" * 70)
    print("         BMI CALCULATOR - EXAMPLE OUTPUTS")
    print("=" * 70)
    print()
    
    for i, example in enumerate(examples, 1):
        bmi = calculate_bmi(example["weight"], example["height"])
        print(f"Example {i}: {example['category']}")
        print(f"  Input: Weight = {example['weight']} kg, Height = {example['height']} m")
        print(f"  Calculation: {example['weight']} / ({example['height']}²) = {bmi:.2f}")
        print(f"  Result: BMI = {bmi:.2f} → {example['category']}")
        print()


class BMICalculatorGUI:
    """
    A Tkinter-based GUI for calculating and tracking BMI.
    Provides an interactive interface with input validation and results display.
    """
    
    def __init__(self, root: tk.Tk) -> None:
        """
        Initialize the BMI Calculator GUI.
        
        Args:
            root (tk.Tk): The main Tkinter window
        """
        self.root = root
        self.root.title("Advanced BMI Tracker")
        self.root.geometry("450x580")
        self.root.resizable(False, False)
        
        # Configure window style
        self.root.configure(bg="#f0f0f0")
        
        # Main title
        title_label = tk.Label(
            self.root,
            text="BMI Calculator",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        title_label.pack(pady=20)
        
        # Input frame with border
        input_frame = tk.Frame(self.root, bg="white", relief=tk.RAISED, bd=2)
        input_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=False)
        
        # Weight input frame
        weight_frame = tk.Frame(input_frame, bg="white")
        weight_frame.pack(pady=15, padx=20, fill=tk.X)
        
        weight_label = tk.Label(
            weight_frame,
            text="Weight (kg):",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#333333",
            width=15,
            anchor="w"
        )
        weight_label.pack(side=tk.LEFT, padx=5)
        
        self.weight_entry = tk.Entry(weight_frame, font=("Arial", 11), width=18, bd=2)
        self.weight_entry.pack(side=tk.LEFT, padx=5)
        
        # Height input frame
        height_frame = tk.Frame(input_frame, bg="white")
        height_frame.pack(pady=15, padx=20, fill=tk.X)
        
        height_label = tk.Label(
            height_frame,
            text="Height (m):",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#333333",
            width=15,
            anchor="w"
        )
        height_label.pack(side=tk.LEFT, padx=5)
        
        self.height_entry = tk.Entry(height_frame, font=("Arial", 11), width=18, bd=2)
        self.height_entry.pack(side=tk.LEFT, padx=5)
        
        # Calculate button
        calculate_btn = tk.Button(
            self.root,
            text="Calculate BMI",
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=12,
            command=self.calculate_button_click,
            cursor="hand2",
            relief=tk.RAISED,
            bd=2
        )
        calculate_btn.pack(pady=15)
        
        # Results frame with border
        results_frame = tk.Frame(self.root, bg="#e8f5e9", relief=tk.SUNKEN, bd=2)
        results_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Status label
        self.result_label = tk.Label(
            results_frame,
            text="Enter weight and height to calculate",
            font=("Arial", 10, "italic"),
            bg="#e8f5e9",
            fg="#666666"
        )
        self.result_label.pack(pady=10)
        
        # BMI value display
        self.bmi_value_label = tk.Label(
            results_frame,
            text="",
            font=("Arial", 18, "bold"),
            bg="#e8f5e9",
            fg="#1976D2"
        )
        self.bmi_value_label.pack(pady=10)
        
        # Category display
        self.category_label = tk.Label(
            results_frame,
            text="",
            font=("Arial", 15, "bold"),
            bg="#e8f5e9",
            fg="#D32F2F",
            wraplength=350
        )
        self.category_label.pack(pady=15)
        
        # Category description
        self.description_label = tk.Label(
            results_frame,
            text="",
            font=("Arial", 9),
            bg="#e8f5e9",
            fg="#555555",
            wraplength=350,
            justify=tk.CENTER
        )
        self.description_label.pack(pady=10)
        
        # Clear button
        clear_btn = tk.Button(
            self.root,
            text="Clear",
            font=("Arial", 10, "bold"),
            bg="#f44336",
            fg="white",
            padx=20,
            pady=8,
            command=self.clear_fields,
            cursor="hand2",
            relief=tk.RAISED,
            bd=2
        )
        clear_btn.pack(pady=10)
        
        # View History button
        history_btn = tk.Button(
            self.root,
            text="View History",
            font=("Arial", 10, "bold"),
            bg="#2196F3",
            fg="white",
            padx=20,
            pady=8,
            command=self.show_history,
            cursor="hand2",
            relief=tk.RAISED,
            bd=2
        )
        history_btn.pack(pady=5)
    
    def calculate_button_click(self) -> None:
        """
        Handle the Calculate button click event.
        Validates input, calculates BMI, and displays results.
        Displays error messages for invalid input.
        """
        try:
            # Retrieve and validate input
            weight_str = self.weight_entry.get().strip()
            height_str = self.height_entry.get().strip()
            
            # Check if fields are empty
            if not weight_str or not height_str:
                messagebox.showerror(
                    "Input Error",
                    "Please enter both weight and height values."
                )
                return
            
            # Convert to float
            weight_kg = float(weight_str)
            height_m = float(height_str)
            
            # Validate positive values
            if weight_kg <= 0 or height_m <= 0:
                messagebox.showerror(
                    "Invalid Input",
                    "Weight and height must be positive numbers greater than zero."
                )
                return
            
            # Calculate BMI
            bmi = calculate_bmi(weight_kg, height_m)
            category = classify_bmi(bmi)
            
            # Get category description and color
            category_info = self.get_category_info(bmi)
            
            # Save to history
            current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_history(current_date, bmi, category)
            
            # Display results
            self.result_label.config(
                text="✓ BMI Calculation Complete",
                fg="#2E7D32"
            )
            self.bmi_value_label.config(text=f"{bmi:.2f}")
            self.category_label.config(
                text=category,
                fg=category_info["color"]
            )
            self.description_label.config(
                text=category_info["description"]
            )
            
        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Please enter valid numeric values for weight and height.\nExample: Weight = 70, Height = 1.75"
            )
            self.clear_results()
    
    def get_category_info(self, bmi: float) -> dict:
        """
        Get category information including color and description.
        
        Args:
            bmi (float): The BMI value
            
        Returns:
            dict: Contains color and description for the category
        """
        if bmi < 18.5:
            return {
                "color": "#1976D2",
                "description": "Underweight - Consider consulting a healthcare provider"
            }
        elif 18.5 <= bmi < 25.0:
            return {
                "color": "#388E3C",
                "description": "Normal Weight - Keep up the healthy lifestyle!"
            }
        elif 25.0 <= bmi < 30.0:
            return {
                "color": "#F57C00",
                "description": "Overweight - Consider increasing physical activity"
            }
        else:  # bmi >= 30.0
            return {
                "color": "#D32F2F",
                "description": "Obese - Consult with a healthcare provider"
            }
    
    def clear_fields(self) -> None:
        """Clear all input fields and results."""
        self.weight_entry.delete(0, tk.END)
        self.height_entry.delete(0, tk.END)
        self.clear_results()
        self.weight_entry.focus()
    
    def show_history(self) -> None:
        """
        Display BMI calculation history in a new window.
        Shows all entries from the CSV file in a scrollable list.
        """
        # Load history from file
        history = load_history()
        
        if not history:
            messagebox.showinfo(
                "BMI History",
                "No history records found. Start calculating BMI to build history!"
            )
            return
        
        # Create a new top-level window
        history_window = tk.Toplevel(self.root)
        history_window.title("BMI Calculation History")
        history_window.geometry("600x400")
        history_window.resizable(True, True)
        
        # Title label
        title_label = tk.Label(
            history_window,
            text="BMI Calculation History",
            font=("Arial", 14, "bold"),
            bg="#2196F3",
            fg="white",
            pady=10
        )
        title_label.pack(fill=tk.X)
        
        # Create frame for scrollbar and listbox
        list_frame = tk.Frame(history_window)
        list_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox with scrollbar
        history_listbox = tk.Listbox(
            list_frame,
            font=("Courier", 10),
            yscrollcommand=scrollbar.set,
            relief=tk.SUNKEN,
            bd=2
        )
        history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=history_listbox.yview)
        
        # Insert header
        history_listbox.insert(tk.END, "Date & Time          | BMI Value | Category")
        history_listbox.insert(tk.END, "-" * 55)
        
        # Insert history records
        for entry in history:
            date, bmi_value, category = entry
            # Format: Date | BMI | Category
            formatted_entry = f"{date:<20} | {bmi_value:>9} | {category}"
            history_listbox.insert(tk.END, formatted_entry)
        
        # Stats frame
        stats_frame = tk.Frame(history_window, bg="#f0f0f0")
        stats_frame.pack(padx=10, pady=10, fill=tk.X)
        
        # Calculate stats
        total_records = len(history)
        bmi_values = [float(entry[1]) for entry in history]
        avg_bmi = sum(bmi_values) / len(bmi_values) if bmi_values else 0
        
        stats_text = f"Total Records: {total_records} | Average BMI: {avg_bmi:.2f}"
        stats_label = tk.Label(
            stats_frame,
            text=stats_text,
            font=("Arial", 10, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        stats_label.pack()
        
        # Button frame
        btn_frame = tk.Frame(history_window)
        btn_frame.pack(pady=10)
        
        # Export button
        export_btn = tk.Button(
            btn_frame,
            text="Export CSV",
            font=("Arial", 10),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=8,
            command=lambda: self.export_history(history),
            cursor="hand2"
        )
        export_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear history button
        clear_history_btn = tk.Button(
            btn_frame,
            text="Clear History",
            font=("Arial", 10),
            bg="#f44336",
            fg="white",
            padx=15,
            pady=8,
            command=lambda: self.clear_history(history_window),
            cursor="hand2"
        )
        clear_history_btn.pack(side=tk.LEFT, padx=5)
    
    def export_history(self, history: list) -> None:
        """
        Export history to a new CSV file with timestamp.
        
        Args:
            history (list): List of history entries
        """
        if not history:
            messagebox.showwarning("Export", "No history to export!")
            return
        
        export_filename = f"bmi_history_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        try:
            with open(export_filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "BMI Value", "Category"])
                writer.writerows(history)
            
            messagebox.showinfo(
                "Export Successful",
                f"History exported to:\n{export_filename}"
            )
        except IOError as e:
            messagebox.showerror("Export Error", f"Failed to export: {e}")
    
    def clear_history(self, history_window: tk.Toplevel) -> None:
        """
        Clear all history records after confirmation.
        
        Args:
            history_window (tk.Toplevel): The history window to close
        """
        if messagebox.askyesno(
            "Clear History",
            "Are you sure you want to delete all BMI history records?\nThis action cannot be undone."
        ):
            csv_file = "bmi_history.csv"
            try:
                if os.path.exists(csv_file):
                    os.remove(csv_file)
                messagebox.showinfo("Success", "History cleared successfully!")
                history_window.destroy()
            except IOError as e:
                messagebox.showerror("Error", f"Failed to clear history: {e}")
    
    def clear_results(self) -> None:
        """Clear the result display."""
        self.result_label.config(
            text="Enter weight and height to calculate",
            fg="#666666"
        )
        self.bmi_value_label.config(text="")
        self.category_label.config(text="")
        self.description_label.config(text="")


def run_gui() -> None:
    """Launch the Tkinter GUI application."""
    root = tk.Tk()
    gui = BMICalculatorGUI(root)
    
    # Handle window close gracefully
    def on_closing():
        root.quit()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    import sys
    
    # Check if user wants to see examples
    if len(sys.argv) > 1 and sys.argv[1] == "--examples":
        print_examples()
    elif len(sys.argv) > 1 and sys.argv[1] == "--gui":
        run_gui()
    else:
        run_cli_calculator()
