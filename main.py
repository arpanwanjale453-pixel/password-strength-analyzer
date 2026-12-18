from colorama import Fore, init
import getpass

init(autoreset=True)

common_passwords = {
    "password", "password123", "123456", "qwerty",
    "admin", "letmein", "welcome", "iloveyou"
}


def detect_patterns(password):
    warnings = []
    text = password.lower()

    # Detect repeated characters
    for i in range(len(text) - 2):
        if text[i] == text[i + 1] == text[i + 2]:
            warnings.append("Repeated characters detected")
            break

    # Detect sequential characters
    for i in range(len(text) - 2):
        a, b, c = text[i:i + 3]

        if (a.isascii() and a.isalnum()
                and b.isascii() and b.isalnum()
                and c.isascii() and c.isalnum()):
            if ord(b) == ord(a) + 1 and ord(c) == ord(b) + 1:
                warnings.append("Sequential characters detected")
                break

    # Detect keyboard patterns
    keyboard_patterns = [
        "qwerty", "asdfgh", "zxcvbn",
        "qwertyui", "123456", "654321"
    ]

    for pattern in keyboard_patterns:
        if pattern in text:
            warnings.append("Common keyboard or number pattern detected")
            break

    return warnings


def analyze_password(password):
    checks = {
        "length": len(password) >= 12,
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "number": any(c.isdigit() for c in password),
        "special": any(not c.isalnum() for c in password)
    }

    is_common = password.lower() in common_passwords
    score = sum(checks.values())

    if is_common:
        strength = "Weak"
    elif score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    recommendations = []

    for check, passed in checks.items():
        if not passed:
            recommendations.append(check)

    if is_common:
        recommendations.append(
            "Avoid common and predictable passwords"
        )

    return score, strength, checks, recommendations


def main():
    print(Fore.CYAN + "=" * 40)
    print(Fore.CYAN + "   PASSWORD STRENGTH ANALYZER")
    print(Fore.CYAN + "   Cybersecurity Project 01")
    print(Fore.CYAN + "=" * 40)

    password = getpass.getpass("Enter password to analyze: ")

    score, strength, checks, recommendations = analyze_password(password)
    patterns = detect_patterns(password)

    # Set strength color
    if strength == "Weak":
        color = Fore.RED
    elif strength == "Moderate":
        color = Fore.YELLOW
    else:
        color = Fore.GREEN

    # Create password meter
    meter = "█" * score + "░" * (5 - score)

    print("\n" + "=" * 35)
    print("         ANALYSIS RESULTS")
    print("=" * 35)

    print("Score:", score, "/ 5")
    print("Strength:", color + strength)
    print("Password Meter:", color + meter)

    print("\nSecurity Checks:")

    for check, passed in checks.items():
        status = "PASS" if passed else "FAIL"

        if passed:
            print(Fore.GREEN + f"[{status}] {check}")
        else:
            print(Fore.RED + f"[{status}] {check}")

    print("\nRecommendations:")

    if not recommendations:
        print(Fore.GREEN + "No failed checks!")
    else:
        for recommendation in recommendations:
            print(Fore.YELLOW + "- " + recommendation)

    print("\nPattern Analysis:")

    if not patterns:
        print(Fore.GREEN + "No obvious patterns detected!")
    else:
        for warning in patterns:
            print(Fore.RED + "[WARNING] " + warning)

    if password.lower() in common_passwords:
        print(Fore.RED + "\nWARNING: This is a common password!")

    print("=" * 35)


if __name__ == "__main__":
    main()
