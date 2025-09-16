# Package Sorter System

A Python-based package sorting system for Thoughtful's robotic automation factory that categorizes packages into STANDARD, SPECIAL, or REJECTED stacks based on their dimensions and mass.

## Requirements

- Python 3.x (tested with Python 3.11)
- No external dependencies required - uses only Python standard library

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Ensure Python is installed on your system

## How to Run

### Option 1: Interactive Command Line Interface

Run the main application to test packages interactively:

```bash
python package_sorter.py
```

This will start an interactive session where you can:
- Enter package dimensions (width, height, length in cm)
- Enter package mass (in kg)  
- Get detailed analysis and classification results
- Type 'quit' to exit

### Option 2: Run the Test Suite

Execute the comprehensive test suite to verify functionality:

```bash
python test_package_sorter.py
```

This runs all 8 test cases covering:
- All classification categories
- Boundary conditions
- Edge cases
- Input validation
- Real-world examples

### Option 3: Use the Function Directly

Import and use the `sort()` function in your own code:

```python
from package_sorter import sort

# Example usage
result = sort(width=100, height=100, length=100, mass=25)
print(result)  # Output: "REJECTED" (bulky and heavy)

result = sort(width=50, height=30, length=20, mass=15)
print(result)  # Output: "STANDARD" (not bulky or heavy)
```

## Package Classification Rules

- **STANDARD**: Packages that are neither bulky nor heavy
- **SPECIAL**: Packages that are either bulky OR heavy (but not both)
- **REJECTED**: Packages that are both bulky AND heavy

### Bulky Criteria
A package is considered bulky if:
- Volume (width × height × length) ≥ 1,000,000 cm³ **OR**
- Any dimension ≥ 150 cm

### Heavy Criteria
A package is considered heavy if:
- Mass ≥ 20 kg

## Example Usage

```bash
$ python package_sorter.py
=== Thoughtful Robotic Automation Package Sorter ===
Enter package dimensions (cm) and mass (kg) to determine sorting category
Type 'quit' to exit

Enter command (or 'quit' to exit): 
Enter package details:
Width (cm): 80
Height (cm): 60
Length (cm): 120
Mass (kg): 15

--- PACKAGE ANALYSIS ---
Dimensions: 80.0 x 60.0 x 120.0 cm
Volume: 576,000 cm³
Mass: 15.0 kg
Is Bulky: No
Is Heavy: No
RESULT: STANDARD
-------------------------
```

## Input Validation

The system includes comprehensive input validation:
- All dimensions and mass must be positive values
- Invalid inputs will display helpful error messages
- Zero or negative values are rejected

## Files

- `package_sorter.py` - Main application with sort() function and CLI
- `test_package_sorter.py` - Comprehensive test suite
- `README.md` - This documentation file