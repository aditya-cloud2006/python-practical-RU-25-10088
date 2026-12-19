"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 1
Question Number: 1.2
Title: Text Forensics & Password Policy Auditor
"""

import string
import sys


# ---------- Text forensics ----------

def clean_word(word):
    """Strip punctuation from both ends and lower-case a word."""
    return word.strip(string.punctuation).lower()


def character_breakdown(text):
    """Count uppercase, lowercase, digits, special symbols and spaces."""
    counts = {
        "uppercase": 0,
        "lowercase": 0,
        "digits": 0,
        "special symbols": 0,
        "spaces": 0,
    }
    for ch in text:
        if ch.isupper():        # built-in string method
            counts["uppercase"] += 1
        elif ch.islower():
            counts["lowercase"] += 1
        elif ch.isdigit():
            counts["digits"] += 1
        elif ch.isspace():
            counts["spaces"] += 1
        else:
            counts["special symbols"] += 1
    return counts


def palindrome_words(text):
    """Words (length > 1) that read the same forwards and backwards."""
    found = []
    for word in text.split():
        cleaned = clean_word(word)
        # String slicing [::-1] reverses the word.
        if len(cleaned) > 1 and cleaned == cleaned[::-1]:
            if cleaned not in found:
                found.append(cleaned)
    return found


def reversed_words(text):
    """Each word reversed, e.g. 'hello world' -> ['olleh', 'dlrow']."""
    # Strip punctuation first so 'radar!' reverses to 'radar', not '!radar'.
    return [word.strip(string.punctuation)[::-1] for word in text.split()]


def mask_email(word):
    """Mask an email: aditya.kumar@gmail.com -> a***@gmail.com"""
    username, _, domain = word.partition("@")
    if not username:
        return word
    # Slicing keeps only the first character of the username.
    return username[:1] + "***@" + domain


def mask_phone(word):
    """Mask a phone number, keeping only the last 2 digits: ******10"""
    digits = [ch for ch in word if ch.isdigit()]
    if len(digits) < 7:
        return word  # too short to be a phone number
    return "*" * (len(digits) - 2) + "".join(digits[-2:])  # slice last 2


def masked_preview(text):
    """Return the paragraph with emails and phone numbers masked."""
    masked = []
    for word in text.split():
        stripped = word.strip(string.punctuation)
        if "@" in stripped and "." in stripped:
            masked.append(mask_email(stripped))
        elif sum(ch.isdigit() for ch in stripped) >= 7:
            masked.append(mask_phone(stripped))
        else:
            masked.append(word)
    return " ".join(masked)


def analyse_paragraph(text):
    words = text.split()  # built-in split() on whitespace
    # Sentence count: '.', '!' or '?' followed by a space or end of text.
    # (This avoids counting dots inside an email address as sentences.)
    sentences = 0
    for index, ch in enumerate(text):
        if ch in ".!?":
            next_char = text[index + 1] if index + 1 < len(text) else " "
            if next_char.isspace():
                sentences += 1
    counts = character_breakdown(text)
    palindromes = palindrome_words(text)
    reversed_list = reversed_words(text)

    print("\n---------- Text Forensics Report ----------")
    print(f"Paragraph      : {text}")
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {sentences}")
    print(f"Total characters: {len(text)}")
    print("Character breakdown:")
    for label, value in counts.items():
        print(f"  {label:<16}: {value}")
    print(f"Palindrome words: {palindromes if palindromes else 'none found'}")
    print(f"Reversed words  : {reversed_list}")
    # Whole paragraph with word order reversed (slicing on the list).
    print(f"Words in reverse order: {' '.join(words[::-1])}")
    # Slicing preview: first 40 characters of the paragraph.
    print(f"Preview (first 40 characters): {text[:40]}...")
    print(f"Masked preview : {masked_preview(text)}")


# ---------- Password policy auditor ----------

def audit_password(password):
    """Check a password against 5 rules and give a strength score / 5."""
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(ch in string.punctuation for ch in password)
    has_space = any(ch.isspace() for ch in password)

    rules = [
        ("Length at least 10 characters", len(password) >= 10),
        ("Mixed case (uppercase + lowercase)", has_upper and has_lower),
        ("Contains at least one digit", has_digit),
        ("Contains at least one symbol", has_symbol),
        ("No spaces", not has_space),
    ]

    score = sum(1 for _, passed in rules if passed)

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    # Masked display of the password itself using slicing.
    if len(password) > 2:
        shown = password[:1] + "*" * (len(password) - 2) + password[-1:]
    else:
        shown = "*" * len(password)

    print("\n---------- Password Policy Audit ----------")
    print(f"Password (masked): {shown}  (length {len(password)})")
    for label, passed in rules:
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {label}")
    print(f"Strength score: {score} / 5  ({strength})")
    return score


# ---------- Interactive run ----------

def run_interactive():
    print("Welcome to the Text Forensics & Password Policy Auditor!")
    paragraph = input("\nEnter a multi-word paragraph:\n> ").strip()
    while not paragraph:
        paragraph = input("Paragraph cannot be empty. Please enter it again:\n> ").strip()

    password = input("\nEnter a candidate password to audit: ")

    analyse_paragraph(paragraph)
    audit_password(password)


# ---------- Demo mode (no input needed) ----------

def run_demo():
    print("=== DEMO MODE: Text Forensics & Password Policy Auditor ===")
    print("Running fixed sample data through every feature.")

    sample_paragraph = (
        "Madam level radar! Aditya is learning Python in 2026. "
        "Contact him at aditya.kumar@gmail.com or call 9876543210 today. "
        "Was it a racecar? Yes, it was a racecar."
    )
    analyse_paragraph(sample_paragraph)

    print("\nSample password 1 (strong):")
    audit_password("Prayoglok@2026")

    print("\nSample password 2 (weak, for comparison):")
    audit_password("abc 123")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
