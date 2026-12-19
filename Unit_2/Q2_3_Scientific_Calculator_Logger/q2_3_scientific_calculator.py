"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 2
Question Number: Q2.3
Title: Fault-Tolerant Scientific Calculator & Logger
"""

import math
import sys


class NegativeSqrtError(Exception):
    """Custom exception raised when square root of a negative number is tried."""
    pass


# In-memory history: list of dictionaries, one per VALID calculation.
history = []


def log_calculation(operation, expression, result):
    """Add a valid calculation to the history list."""
    history.append({
        "operation": operation,
        "expression": expression,
        "result": result,
    })


def calculate(operation, *operands):
    """
    Perform one calculation with full try-except-else-finally handling.
    Returns the result, or None if an error occurred (program does not crash).
    """
    expression = f"{operation}{operands}"
    result = None
    success = False
    try:
        if operation == "add":
            result = operands[0] + operands[1]
            expression = f"{operands[0]} + {operands[1]}"
        elif operation == "subtract":
            result = operands[0] - operands[1]
            expression = f"{operands[0]} - {operands[1]}"
        elif operation == "multiply":
            result = operands[0] * operands[1]
            expression = f"{operands[0]} * {operands[1]}"
        elif operation == "divide":
            expression = f"{operands[0]} / {operands[1]}"
            # Raises ZeroDivisionError if second operand is 0
            result = operands[0] / operands[1]
        elif operation == "power":
            expression = f"{operands[0]} ^ {operands[1]}"
            # math.pow can raise OverflowError for very large results
            result = math.pow(operands[0], operands[1])
        elif operation == "sqrt":
            expression = f"sqrt({operands[0]})"
            if operands[0] < 0:
                raise NegativeSqrtError(
                    f"Square root of negative number {operands[0]} is not allowed."
                )
            result = math.sqrt(operands[0])
        elif operation == "log":
            # math.log raises ValueError for log of 0 or negative numbers
            base = operands[1] if len(operands) > 1 else 10
            expression = f"log{base}({operands[0]})"
            # math.log10 gives exact results for base 10
            result = math.log10(operands[0]) if base == 10 else math.log(operands[0], base)
        elif operation == "ln":
            expression = f"ln({operands[0]})"
            result = math.log(operands[0])  # natural log, ValueError if <= 0
        elif operation == "sin":
            result = math.sin(math.radians(operands[0]))
            expression = f"sin({operands[0]} degrees)"
        elif operation == "cos":
            result = math.cos(math.radians(operands[0]))
            expression = f"cos({operands[0]} degrees)"
        elif operation == "tan":
            result = math.tan(math.radians(operands[0]))
            expression = f"tan({operands[0]} degrees)"
        else:
            raise ValueError(f"Unknown operation: {operation}")

    except NegativeSqrtError as e:
        print(f"  [NegativeSqrtError] {e}")
    except ZeroDivisionError:
        print(f"  [ZeroDivisionError] Cannot divide by zero: {expression}")
    except OverflowError:
        print(f"  [OverflowError] Result is too large to represent: {expression}")
    except ValueError as e:
        print(f"  [ValueError] Invalid value for {expression}: {e}")
    else:
        # else block runs ONLY when no exception occurred.
        success = True
        log_calculation(operation, expression, result)
        print(f"  {expression} = {result}")
    finally:
        # finally block ALWAYS runs: print audit status for every attempt.
        status = "SUCCESS - logged to history" if success else "FAILED - not logged"
        print(f"  [Audit] Operation '{operation}' -> {status}. "
              f"History size: {len(history)}")

    return result if success else None


def show_history():
    """Print the in-memory history of valid calculations."""
    print("\n--- Calculation History (valid calculations only) ---")
    if not history:
        print("  No valid calculations yet.")
        return
    for i, entry in enumerate(history, start=1):
        print(f"  {i}. [{entry['operation']}] {entry['expression']} = {entry['result']}")
    print(f"  Total valid calculations: {len(history)}")


# ---------------- Demo mode ----------------

def run_demo():
    print("=" * 60)
    print("Q2.3 Fault-Tolerant Scientific Calculator & Logger - DEMO")
    print("=" * 60)

    print("\n-- Arithmetic operations --")
    calculate("add", 15, 7)
    calculate("subtract", 15, 7)
    calculate("multiply", 6, 8)
    calculate("divide", 100, 4)

    print("\n-- Power, square root, logarithm --")
    calculate("power", 2, 10)
    calculate("sqrt", 144)
    calculate("sqrt", 2)
    calculate("log", 1000, 10)
    calculate("ln", math.e)

    print("\n-- Trigonometric operations (degrees) --")
    calculate("sin", 90)
    calculate("cos", 0)
    calculate("cos", 60)
    calculate("tan", 45)

    print("\n-- Error cases (program must not crash) --")
    print("Division by zero:")
    calculate("divide", 10, 0)
    print("Square root of negative number (custom exception):")
    calculate("sqrt", -25)
    print("Logarithm of negative number:")
    calculate("log", -100, 10)
    print("Logarithm of zero:")
    calculate("log", 0, 10)
    print("Natural log of zero:")
    calculate("ln", 0)
    print("Overflow (very large power):")
    calculate("power", 10, 10000)

    print("\n-- Calculator still works after errors --")
    calculate("add", 2, 3)

    show_history()
    print("\nDemo completed successfully.")


# ---------------- Interactive menu ----------------

def read_float(prompt):
    return float(input(prompt))  # may raise ValueError, handled by caller


def interactive_menu():
    print("=" * 60)
    print("Q2.3 Fault-Tolerant Scientific Calculator & Logger")
    print("=" * 60)
    two_operand = {"1": "add", "2": "subtract", "3": "multiply",
                   "4": "divide", "5": "power"}
    one_operand = {"6": "sqrt", "8": "ln", "9": "sin", "10": "cos", "11": "tan"}

    while True:
        print("\n--- MENU ---")
        print("1. Add        2. Subtract   3. Multiply   4. Divide")
        print("5. Power      6. Square root")
        print("7. Log (base) 8. Natural log (ln)")
        print("9. Sin        10. Cos       11. Tan   (angle in degrees)")
        print("12. Show history")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice in two_operand:
                a = read_float("Enter first number: ")
                b = read_float("Enter second number: ")
                calculate(two_operand[choice], a, b)
            elif choice in one_operand:
                a = read_float("Enter number: ")
                calculate(one_operand[choice], a)
            elif choice == "7":
                a = read_float("Enter number: ")
                base = read_float("Enter base [10]: ") if input(
                    "Press Enter for base 10, or type 'b' to give a base: "
                ).strip() == "b" else 10
                calculate("log", a, base)
            elif choice == "12":
                show_history()
            elif choice == "0":
                show_history()
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("  [ValueError] Please enter a valid number.")
        finally:
            print(f"  [Audit] Menu action finished. History size: {len(history)}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        interactive_menu()
