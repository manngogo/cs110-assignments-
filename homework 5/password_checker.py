import stdio
import sys
#imported to use


# Entry point [DO NOT EDIT].
def main():
    pwd = sys.argv[1]
    stdio.writeln(_isValid(pwd))


# Returns True if pwd is a valid password, and False otherwise.
def _isValid(pwd):
    hasDigit = False
    hasUpper = False
    hasLower = False
    hasSpecial = False
    for c in pwd:
        if c.isdigit():
            hasDigit = True
        elif c.isupper():
            hasUpper = True
        elif c.islower():
            hasLower = True
        elif not c.isalnum():
            hasSpecial = True
    return len(pwd) >= 8 and hasDigit and hasUpper and hasLower and hasSpecial


if __name__ == "__main__":
    main()
