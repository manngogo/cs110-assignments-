import stdio
import sys
#imported to use

# Entry point. [DO NOT EDIT].
def main():
    s = sys.argv[1]
    stdio.writef("zeros = %d, ones = %d, total = %d\n", _zeros(s), _ones(s), len(s))


# Return the number of zeros in s.
def _zeros(s):
     # Base case: an empty string has no bits.
    if s == "":
        return 0
    # Count the first bit, then recur on the rest.
    count = 1 if s[0] == "0" else 0
    return count + _zeros(s[1:])


# Return the number of ones in s.
def _ones(s):
    # Base case: an empty string has no bits.
    if s == "":
        return 0
    # Count the first bit, then recur on the rest.
    count = 1 if s[0] == "1" else 0
    return count + _ones(s[1:])


if __name__ == "__main__":
    main()
