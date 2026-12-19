"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 1
Question Number: 1.1
Title: Menu-Driven Number Theory & Pattern Suite
"""

import sys


# ---------- Helper: validated integer input with explicit type casting ----------

def get_int(prompt):
    """Keep asking until the user types a valid whole number."""
    while True:
        text = input(prompt).strip()
        try:
            # Explicit type casting: str -> int
            number = int(text)
            return number
        except ValueError:
            print("  Invalid input. Please enter a whole number (e.g. 42).")
            continue  # re-prompt


# ---------- (a) Prime check and prime factors ----------

def is_prime(number):
    """Return True if number is prime, else False."""
    if number < 2:
        return False
    # Check divisors up to the square root of the number.
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:  # % operator: remainder is 0 -> divisible
            return False
        divisor += 1
    return True


def prime_factors(number):
    """Return the list of prime factors of number (with repetition)."""
    factors = []
    remaining = abs(number)
    divisor = 2
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor  # floor-division operator
        divisor += 1
    if remaining > 1:
        factors.append(remaining)
    return factors


def prime_option(number):
    print(f"\nNumber: {number}")
    if is_prime(number):
        print(f"  {number} is a PRIME number.")
    else:
        print(f"  {number} is NOT a prime number.")
    if number in (0, 1, -1):
        print("  Prime factors: none (0 and 1 have no prime factors).")
    else:
        factors = prime_factors(number)
        joined = " x ".join(str(f) for f in factors)
        print(f"  Prime factors: {factors}")
        print(f"  {abs(number)} = {joined}")


# ---------- (b) Armstrong and palindrome verification ----------

def is_armstrong(number):
    """Armstrong: sum of digits raised to (number of digits) equals itself.
    Example: 153 = 1^3 + 5^3 + 3^3 = 153."""
    digits = str(abs(number))          # int -> str for digit access
    power = len(digits)
    total = 0
    for ch in digits:                   # for loop over each digit character
        total += int(ch) ** power       # explicit casting + ** operator
    return total == abs(number)


def is_palindrome_number(number):
    """Palindrome: reads the same forwards and backwards, e.g. 121."""
    text = str(abs(number))
    return text == text[::-1]           # string slicing to reverse


def armstrong_palindrome_option(number):
    print(f"\nNumber: {number}")
    if is_armstrong(number):
        print(f"  {number} is an ARMSTRONG number.")
    else:
        print(f"  {number} is NOT an Armstrong number.")
    if is_palindrome_number(number):
        print(f"  {number} is a PALINDROME number.")
    else:
        print(f"  {number} is NOT a palindrome number.")


# ---------- (c) GCD and LCM using operators ----------

def find_gcd(first, second):
    """Greatest Common Divisor by Euclid's algorithm using % operator."""
    a, b = abs(first), abs(second)
    while b != 0:
        a, b = b, a % b
    return a


def find_lcm(first, second):
    """Least Common Multiple: |a * b| // GCD(a, b)."""
    if first == 0 or second == 0:
        return 0
    return abs(first * second) // find_gcd(first, second)


def gcd_lcm_option(first, second):
    print(f"\nNumbers: {first} and {second}")
    print(f"  GCD({first}, {second}) = {find_gcd(first, second)}")
    print(f"  LCM({first}, {second}) = {find_lcm(first, second)}")


# ---------- (d) Numeric pyramid pattern with nested loops ----------

def print_pyramid(rows):
    """Print a centred numeric pyramid using nested for loops.

    Example for rows = 5:
            1
          1 2 1
        1 2 3 2 1
      1 2 3 4 3 2 1
    1 2 3 4 5 4 3 2 1
    """
    print(f"\nNumeric pyramid with {rows} row(s):")
    for row in range(1, rows + 1):              # outer loop: each row
        line = ""
        for _ in range(rows - row):             # inner loop 1: leading spaces
            line += "  "
        for value in range(1, row + 1):         # inner loop 2: counting up
            line += f"{value} "
        for value in range(row - 1, 0, -1):     # inner loop 3: counting down
            line += f"{value} "
        print(line.rstrip())


# ---------- Menu ----------

def show_menu():
    print("\n========== Number Theory & Pattern Suite ==========")
    print("  1. Prime check and prime factors")
    print("  2. Armstrong and palindrome verification")
    print("  3. GCD and LCM calculation")
    print("  4. Numeric pyramid pattern")
    print("  5. (Coming soon) Future feature")
    print("  0. Exit")
    print("===================================================")


def run_menu():
    """Interactive menu loop using while + if-elif-else + break/continue/pass."""
    print("Welcome to the Menu-Driven Number Theory & Pattern Suite!")
    while True:  # main menu loop, runs until the user chooses Exit
        show_menu()
        choice_text = input("Enter your choice (0-5): ").strip()

        # Validate the choice: it must be a number.
        try:
            choice = int(choice_text)  # explicit type casting
        except ValueError:
            print("  Invalid choice. Please enter a number from the menu.")
            continue  # re-prompt

        if choice == 1:
            number = get_int("Enter a number: ")
            prime_option(number)
        elif choice == 2:
            number = get_int("Enter a number: ")
            armstrong_palindrome_option(number)
        elif choice == 3:
            first = get_int("Enter the first number: ")
            second = get_int("Enter the second number: ")
            gcd_lcm_option(first, second)
        elif choice == 4:
            rows = get_int("Enter the number of rows (1-9): ")
            if 1 <= rows <= 9:
                print_pyramid(rows)
            else:
                print("  Please enter rows between 1 and 9 so the pyramid stays neat.")
        elif choice == 5:
            # Placeholder for a future option.
            pass
            print("  This feature is coming soon. Please choose another option.")
        elif choice == 0:
            print("Thank you for using the suite. Goodbye!")
            break  # exit the menu loop
        else:
            print("  Invalid choice. Please enter a number from 0 to 5.")
            continue  # re-prompt


# ---------- Demo mode (no input needed) ----------

def run_demo():
    print("=== DEMO MODE: Menu-Driven Number Theory & Pattern Suite ===")
    print("Running fixed sample data through every menu option.\n")

    show_menu()

    print("\n--- Option 1: Prime check and prime factors ---")
    prime_option(84)    # composite number
    prime_option(97)    # prime number
    prime_option(1)     # edge case

    print("\n--- Option 2: Armstrong and palindrome verification ---")
    armstrong_palindrome_option(153)   # Armstrong
    armstrong_palindrome_option(121)   # palindrome
    armstrong_palindrome_option(123)   # neither

    print("\n--- Option 3: GCD and LCM calculation ---")
    gcd_lcm_option(36, 48)
    gcd_lcm_option(7, 5)              # co-prime numbers

    print("\n--- Option 4: Numeric pyramid pattern ---")
    print_pyramid(5)

    print("\n--- Option 5: Future feature (pass placeholder) ---")
    pass  # placeholder, exactly as in the interactive menu
    print("  This feature is coming soon. Please choose another option.")

    print("\n--- Invalid choice handling ---")
    print("  Sample invalid choice: 9 -> Invalid choice. Please enter a number from 0 to 5. (re-prompt with continue)")

    print("\n--- Option 0: Exit ---")
    print("Thank you for using the suite. Goodbye! (menu loop ends with break)")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_menu()
