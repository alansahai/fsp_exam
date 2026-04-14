import sys
from mypackage import math_ops

def main():
    if len(sys.argv) != 3:
        print("Usage: python main_1.py <n1> <n2>")
        sys.exit(1)
        
    try: 
        num1 = float(sys.argv[1])
        num2 = float(sys.argv[2])
        result = math_ops.multiply_numbers(num1, num2)
        print(f"The product of {num1} and {num2} is: {result}")
    except ValueError:
        print("Error: Please enter a valid number.")

if __name__ == "__main__":
    main()