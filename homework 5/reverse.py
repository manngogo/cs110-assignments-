import stdio
import sys
#imported to use


# Entry point [DO NOT EDIT].
def main():
    s = sys.argv[1]
    stdio.writeln(_reverse(s))


# Returns the reverse of the string s.
def _reverse(s):
    # Base case.
    if s == "":
        return ""
    # Last character followed by the reverse of everything before it.
    return s[-1] + _reverse(s[:-1])


if __name__ == "__main__":
    main()
