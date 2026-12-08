import stdio
import sys
#imported to use


# Entry point [DO NOT EDIT].
def main():
    s = sys.argv[1]
    stdio.writeln(_isPalindrome(s))


# Returns True if s is a palindrome, and False otherwise.
def _isPalindrome(s):
    # Base case: a string of length 0 or 1 reads the same both ways.
    if len(s) <= 1:
        return True
    # The ends must match, and the middle must be a palindrome.
    return s[0] == s[-1] and _isPalindrome(s[1:-1])


if __name__ == "__main__":
    main()
