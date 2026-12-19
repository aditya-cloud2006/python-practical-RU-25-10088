"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 2
Question Number: Q2.2
Title: Functional Data Pipeline & Recursive Toolkit
"""

import sys

# Global variable: counts total operations executed in the program.
# It is updated inside functions using the `global` keyword.
total_operations = 0


def count_operation():
    """Increase the global operation counter by 1."""
    global total_operations
    total_operations += 1


# ---------------- (a) Recursive functions ----------------

def fibonacci(n):
    """Return nth Fibonacci number (recursive). fibonacci(0)=0, fibonacci(1)=1."""
    count_operation()
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_sequence(terms):
    """Return list of first `terms` Fibonacci numbers using recursion."""
    return [fibonacci(i) for i in range(terms)]


def factorial(n):
    """Return factorial of n (recursive)."""
    count_operation()
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def recursive_list_sum(numbers, index=0):
    """Return sum of list elements recursively."""
    count_operation()
    if index >= len(numbers):
        return 0
    return numbers[index] + recursive_list_sum(numbers, index + 1)


def recursive_binary_search(numbers, target, low=0, high=None):
    """Search target in a sorted list recursively. Return index or -1."""
    count_operation()
    if high is None:
        high = len(numbers) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    if target < numbers[mid]:
        return recursive_binary_search(numbers, target, low, mid - 1)
    return recursive_binary_search(numbers, target, mid + 1, high)


# ---------------- (b) Default / keyword args, local vs global scope ----------------

def greet_user(name="Student", greeting="Hello"):
    """
    Demonstrate default arguments.
    Called without arguments -> defaults are used.
    Called with keyword arguments -> values are given by name.
    """
    count_operation()
    # `message` is a LOCAL variable: it exists only inside this function.
    message = f"{greeting}, {name}!"
    return message


def apply_discount(price, discount_percent=10, currency="Rs."):
    """Default arguments + keyword arguments example."""
    count_operation()
    local_discount = price * discount_percent / 100  # local variable
    final_price = price - local_discount            # local variable
    return f"{currency} {final_price:.2f} (saved {currency} {local_discount:.2f})"


def scope_demo():
    """Show local vs global scope clearly."""
    count_operation()
    total_operations_local = 999  # local variable, does NOT change the global one
    print(f"  Inside scope_demo(), local total_operations_local = {total_operations_local}")
    print(f"  Inside scope_demo(), global total_operations     = {total_operations}")
    print("  The local variable disappears after the function ends;")
    print("  the global counter keeps its value for the whole program.")


# ---------------- (c) Functional data pipeline: map / lambda / filter ----------------

def run_pipeline(numbers, discount_percent=10):
    """
    Data-transformation pipeline on a user-supplied list:
      1. filter() + lambda : clean (remove) negative numbers
      2. filter() + lambda : extract even numbers
      3. map() + lambda    : squared values
      4. map() + lambda    : discounted values
    Returns a dictionary of all results.
    """
    count_operation()
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    odds = list(filter(lambda x: x % 2 != 0, cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount_percent / 100), 2), cleaned))
    return {
        "original": numbers,
        "cleaned_non_negative": cleaned,
        "evens": evens,
        "odds": odds,
        "squared": squared,
        "discounted": discounted,
        "discount_percent": discount_percent,
    }


def print_pipeline_result(result):
    print(f"  Original list            : {result['original']}")
    print(f"  Cleaned (negatives out)  : {result['cleaned_non_negative']}")
    print(f"  Even numbers             : {result['evens']}")
    print(f"  Odd numbers              : {result['odds']}")
    print(f"  Squared (map + lambda)   : {result['squared']}")
    print(f"  Discounted {result['discount_percent']}% (map)    : {result['discounted']}")


# ---------------- Demo mode ----------------

def run_demo():
    print("=" * 60)
    print("Q2.2 Functional Data Pipeline & Recursive Toolkit - DEMO")
    print("=" * 60)

    print("\n(a) Recursive functions")
    print(f"  Fibonacci sequence (10 terms) : {fibonacci_sequence(10)}")
    print(f"  fibonacci(10)                 : {fibonacci(10)}")
    print(f"  factorial(5)                  : {factorial(5)}")
    print(f"  factorial(0)                  : {factorial(0)}")

    sample = [10, 20, 30, 40, 50]
    print(f"  recursive_list_sum({sample}) : {recursive_list_sum(sample)}")

    sorted_list = [5, 12, 18, 25, 34, 47, 59]
    print(f"  Sorted list for binary search : {sorted_list}")
    print(f"  binary_search(25) -> index    : {recursive_binary_search(sorted_list, 25)}")
    print(f"  binary_search(99) -> index    : {recursive_binary_search(sorted_list, 99)} (not found)")

    print("\n(b) Default arguments, keyword arguments, local vs global scope")
    print(f"  greet_user() [defaults]                 : {greet_user()}")
    print(f"  greet_user('Aditya')                    : {greet_user('Aditya')}")
    print(f"  greet_user(greeting='Namaste', name='Aditya') [keyword args]: "
          f"{greet_user(greeting='Namaste', name='Aditya')}")
    print(f"  apply_discount(1000) [default 10%]      : {apply_discount(1000)}")
    print(f"  apply_discount(1000, discount_percent=25) [keyword]: "
          f"{apply_discount(1000, discount_percent=25)}")
    print("  Scope demo:")
    scope_demo()

    print("\n(c) Data pipeline using map(), lambda and filter()")
    user_list = [-15, 8, -3, 12, 7, 20, -1, 5, 16, 9]
    result = run_pipeline(user_list, discount_percent=10)
    print_pipeline_result(result)

    print("\n  Second pipeline example (20% discount):")
    result2 = run_pipeline([100, -50, 200, 33, 44], discount_percent=20)
    print_pipeline_result(result2)

    print(f"\nTotal operations executed (global counter): {total_operations}")
    print("Demo completed successfully.")


# ---------------- Interactive menu ----------------

def read_number_list():
    text = input("Enter numbers separated by spaces (e.g. -5 10 7 20): ").strip()
    if not text:
        return []
    return [float(x) if "." in x else int(x) for x in text.split()]


def interactive_menu():
    print("=" * 60)
    print("Q2.2 Functional Data Pipeline & Recursive Toolkit")
    print("=" * 60)
    while True:
        print("\n--- MENU ---")
        print("1. Fibonacci sequence (recursive)")
        print("2. Factorial (recursive)")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default / keyword arguments + scope demo")
        print("6. Data pipeline (map / lambda / filter)")
        print("7. Show total operations (global counter)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                terms = int(input("How many terms? "))
                print("Sequence:", fibonacci_sequence(terms))
            elif choice == "2":
                n = int(input("Enter a number: "))
                print(f"{n}! = {factorial(n)}")
            elif choice == "3":
                numbers = read_number_list()
                print("Recursive sum =", recursive_list_sum(numbers))
            elif choice == "4":
                numbers = sorted(read_number_list())
                target = float(input("Enter value to search: "))
                if target == int(target):
                    target = int(target)
                index = recursive_binary_search(numbers, target)
                print(f"Sorted list: {numbers}")
                print("Found at index:", index if index != -1 else "Not found")
            elif choice == "5":
                print(greet_user())
                print(greet_user(greeting="Namaste", name="Aditya"))
                print(apply_discount(1000))
                print(apply_discount(1000, discount_percent=25))
                scope_demo()
            elif choice == "6":
                numbers = read_number_list()
                discount = float(input("Discount percent [10]: ") or 10)
                print_pipeline_result(run_pipeline(numbers, discount_percent=discount))
            elif choice == "7":
                print(f"Total operations executed so far: {total_operations}")
            elif choice == "0":
                print(f"Total operations executed: {total_operations}")
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError as e:
            print("Invalid input:", e)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        interactive_menu()
