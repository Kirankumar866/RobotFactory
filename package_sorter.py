def sort(width, height, length, mass):
    """
    Sort packages into STANDARD, SPECIAL, or REJECTED stacks based on volume and mass.
    
    Args:
        width (float): Width in centimeters
        height (float): Height in centimeters  
        length (float): Length in centimeters
        mass (float): Mass in kilograms
        
    Returns:
        str: Stack category - "STANDARD", "SPECIAL", or "REJECTED"
    """
    # Validate input parameters
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All dimensions and mass must be positive values")
    
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = volume >= 1000000 or width >= 150 or height >= 150 or length >= 150
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Apply sorting logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def main():
    """Interactive command-line interface for testing package sorting."""
    print("=== Thoughtful Robotic Automation Package Sorter ===")
    print("Enter package dimensions (cm) and mass (kg) to determine sorting category")
    print("Type 'quit' to exit\n")
    
    while True:
        try:
            user_input = input("Enter command (or 'quit' to exit): ").strip().lower()
            if user_input == 'quit':
                print("Goodbye!")
                break
                
            print("\nEnter package details:")
            width = float(input("Width (cm): "))
            height = float(input("Height (cm): "))
            length = float(input("Length (cm): "))
            mass = float(input("Mass (kg): "))
            
            # Calculate details for user feedback
            volume = width * height * length
            is_bulky = volume >= 1000000 or width >= 150 or height >= 150 or length >= 150
            is_heavy = mass >= 20
            
            result = sort(width, height, length, mass)
            
            print(f"\n--- PACKAGE ANALYSIS ---")
            print(f"Dimensions: {width} x {height} x {length} cm")
            print(f"Volume: {volume:,.0f} cm³")
            print(f"Mass: {mass} kg")
            if is_bulky:
                bulky_status = "Yes"
            else:
                bulky_status = "No"
            
            if is_heavy:
                heavy_status = "Yes"
            else:
                heavy_status = "No"
                
            print(f"Is Bulky: {bulky_status}")
            print(f"Is Heavy: {heavy_status}")
            print(f"RESULT: {result}")
            print("-" * 25 + "\n")
            
        except ValueError as e:
            print(f"Error: {e}")
            print("Please enter valid numeric values.\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()