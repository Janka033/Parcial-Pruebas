"""Password strength checker module for SecureApp kata."""


def check_password_strength(password: str) -> str:
    if password is None or password == "":
        return "Password required"

    has_min_length = len(password) >= 8
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)

    if has_min_length and has_upper and has_digit:
        return "Weak password"

    return "Invalid password"


if __name__ == "__main__":
    # tiny manual check helper
    samples = ["", "Abcdefg1", "abcdefg1", "Abcdefgh", "Abc1"]
    for s in samples:
        print(s, "=>", check_password_strength(s))
