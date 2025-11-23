# Advanced BMI Calculator & Tracker

A professional Python application for calculating Body Mass Index (BMI) with GUI, CLI, data persistence, and history tracking features.

## Features

### Core Functionality
- ✅ **BMI Calculation** - Accurate calculation using formula: BMI = weight (kg) / height (m)²
- ✅ **Health Categorization** - WHO-standard categories:
  - Underweight (BMI < 18.5)
  - Normal Weight (18.5 ≤ BMI < 25.0)
  - Overweight (25.0 ≤ BMI < 30.0)
  - Obese (BMI ≥ 30.0)

### User Interfaces
- **GUI Application** - Modern Tkinter interface with:
  - Intuitive input fields for weight and height
  - Real-time BMI calculation and category display
  - Color-coded results with health recommendations
  - Professional UI with borders and organized layout

- **CLI Application** - Command-line interface with:
  - Interactive user input with validation
  - Error handling for invalid inputs
  - Formatted output display
  - Example mode for learning

### Data Management
- **Automatic History Tracking** - Every calculation is saved with timestamp
- **CSV Data Storage** - Persistent storage in `bmi_history.csv`
- **History Viewer** - View all past calculations with statistics
- **Export Functionality** - Backup history to timestamped CSV files
- **Clear History** - Delete all records with confirmation

## Installation

### Requirements
- Python 3.7 or higher
- tkinter (usually included with Python)

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/bmi-calculator.git
cd bmi-calculator

# No additional packages required - uses only Python standard library!
```

## Usage

### GUI Mode (Recommended)
```bash
python bmi_calculator.py --gui
```
- Enter your weight (kg) and height (m)
- Click "Calculate BMI"
- View your BMI value and health category
- Click "View History" to see all past calculations

### CLI Mode
```bash
python bmi_calculator.py
```
- Interactive command-line interface
- Enter weight and height when prompted
- Results displayed with formatting

### View Examples
```bash
python bmi_calculator.py --examples
```
- Shows example BMI calculations for all categories
- Demonstrates output format

### Export Demo
```bash
python export_demo.py
```
- Demonstrates the export functionality
- Creates a backup CSV file

## File Structure
```
bmi-calculator/
├── bmi_calculator.py      # Main application (CLI + GUI)
├── export_demo.py         # Export functionality demo
├── bmi_history.csv        # History data (auto-created)
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── LICENSE                # License file
```

## How It Works

### BMI Calculation
The application uses the standard BMI formula:
```
BMI = Weight (kg) / Height (m)²
```

### Data Flow
1. **Input** → User enters weight and height
2. **Validation** → Checks for positive numeric values
3. **Calculation** → Computes BMI value
4. **Classification** → Assigns health category
5. **Storage** → Saves to CSV with timestamp
6. **Display** → Shows results with recommendations

### History Management
- Calculations automatically saved to `bmi_history.csv`
- Each entry includes: Date, Time, BMI Value, Category
- View all records in the history window
- Export to backup files with unique timestamps
- Clear history with safety confirmation

## Features in Detail

### Input Validation
- Checks for empty fields
- Validates numeric input
- Ensures positive values only
- Prevents division by zero
- User-friendly error messages

### GUI Components
- **Title Section** - Clear application header
- **Input Frame** - Weight and height entry fields
- **Calculate Button** - Trigger calculation
- **Results Display** - Large, color-coded output
- **Category Description** - Health recommendations
- **Control Buttons** - Clear, View History, Export
- **History Window** - Scrollable list of records

### Data Persistence
- CSV format for compatibility
- Easy to import into Excel/Sheets
- Timestamped backups
- No external database required

## Examples

### Example 1: Underweight
- Input: Weight = 50 kg, Height = 1.75 m
- BMI = 50 / (1.75²) = 16.33
- Category: Underweight
- Recommendation: Consider consulting a healthcare provider

### Example 2: Normal Weight
- Input: Weight = 70 kg, Height = 1.75 m
- BMI = 70 / (1.75²) = 22.86
- Category: Normal Weight
- Recommendation: Keep up the healthy lifestyle!

### Example 3: Overweight
- Input: Weight = 85 kg, Height = 1.75 m
- BMI = 85 / (1.75²) = 27.76
- Category: Overweight
- Recommendation: Consider increasing physical activity

### Example 4: Obese
- Input: Weight = 100 kg, Height = 1.75 m
- BMI = 100 / (1.75²) = 32.65
- Category: Obese
- Recommendation: Consult with a healthcare provider

## API Reference

### Core Functions

#### `calculate_bmi(weight_kg: float, height_m: float) -> float`
Calculates BMI value.
```python
bmi = calculate_bmi(70, 1.75)  # Returns: 22.86
```

#### `classify_bmi(bmi_value: float) -> str`
Classifies BMI into category.
```python
category = classify_bmi(22.86)  # Returns: "Normal Weight"
```

#### `save_history(date: str, bmi_value: float, category: str) -> None`
Saves calculation to history.
```python
save_history("2025-11-23 10:30:00", 22.86, "Normal Weight")
```

#### `load_history() -> list`
Loads all history entries.
```python
history = load_history()  # Returns: list of tuples
```

## Troubleshooting

### GUI doesn't appear
- Ensure tkinter is installed: `python -m tkinter`
- Try running in admin mode
- Check Python version (3.7+)

### History file not found
- History file is created automatically on first calculation
- Check file permissions in the folder
- Ensure write access to the directory

### Export fails
- Check disk space availability
- Verify write permissions
- Ensure valid filename characters

## Future Enhancements
- [ ] Weight tracking graphs/charts
- [ ] Multiple user profiles
- [ ] BMI unit conversion (lbs/inches)
- [ ] Health goal setting
- [ ] Comparison with previous records
- [ ] Database backend option
- [ ] Mobile app version

## License
This project is open source and available under the MIT License.

## Contributing
Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Submit pull requests

## Author
Created as part of the OASIS Internship Program

## Support
For issues or questions:
1. Check the examples: `python bmi_calculator.py --examples`
2. Review this README
3. Test with demo: `python export_demo.py`

---

**Version:** 1.0.0  
**Last Updated:** November 23, 2025  
**Status:** Production Ready ✅
