# Package Sorter System

## Overview

This is a Python-based package sorting system designed for Thoughtful's robotic automation factory. The system automatically categorizes packages into three stacks (STANDARD, SPECIAL, or REJECTED) based on their physical dimensions and mass. The core logic determines if packages are "bulky" (large volume or dimensions) or "heavy" (high mass) to make sorting decisions that optimize automated handling capabilities.

## Recent Changes (September 15, 2025)

- **Completed Implementation**: Fully implemented the `sort(width, height, length, mass)` function according to specifications
- **Business Logic**: Packages are bulky if volume ≥ 1,000,000 cm³ or any dimension ≥ 150 cm; heavy if mass ≥ 20 kg
- **Classification Rules**: STANDARD (not bulky/heavy), SPECIAL (bulky OR heavy), REJECTED (bulky AND heavy)
- **Code Quality**: Eliminated all ternary operators as per requirements, implemented comprehensive input validation
- **Test Suite**: Created 8 test cases covering all scenarios including boundary conditions and edge cases
- **Interactive CLI**: Built command-line interface for testing individual packages with detailed analysis output

## User Preferences

- Preferred communication style: Simple, everyday language
- Code constraint: No ternary operators (fully compliant)
- Testing approach: Comprehensive coverage with clear test organization

## System Architecture

### Core Design Pattern
The system follows a functional programming approach with a single-responsibility principle. The main sorting logic is encapsulated in a pure function that takes physical measurements as input and returns a classification string.

### Input Validation Strategy
The system implements defensive programming with input validation to ensure all dimensions and mass values are positive numbers. Invalid inputs trigger descriptive ValueError exceptions rather than silent failures.

### Classification Logic
The sorting algorithm uses a two-stage evaluation process:
1. **Bulky Detection**: Packages are considered bulky if volume ≥ 1,000,000 cm³ OR any single dimension ≥ 150 cm
2. **Heavy Detection**: Packages are heavy if mass ≥ 20 kg
3. **Stack Assignment**: Uses explicit boolean logic (no ternary operators) to determine final classification

### Testing Architecture
Comprehensive unit test suite with 8 test methods covering:
- All classification categories (STANDARD, SPECIAL, REJECTED)
- Boundary conditions at exact thresholds
- Edge cases with extreme values
- Input validation for invalid data
- Real-world package examples
- All tests pass (8/8) successfully

### User Interface Design
Interactive command-line interface features:
- Package dimension and mass input prompts
- Detailed analysis output showing volume, bulky/heavy status
- Clear classification results with explanatory context
- Graceful error handling and user-friendly feedback

## File Structure

- `package_sorter.py`: Main application with sort() function and CLI interface
- `test_package_sorter.py`: Comprehensive unit test suite
- Workflow configured to run the interactive CLI application

## External Dependencies

### Core Dependencies
- **Python 3.11**: Main runtime environment
- **Python Standard Library**: unittest module for testing framework
- **No external packages required**: The system is designed to run with only Python's built-in modules

### Development Dependencies
- Compatible with Python 3.x
- No database connections required
- No network services or APIs needed
- Self-contained system with no third-party integrations