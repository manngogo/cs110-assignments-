import stdio
import sys
#imported to use


# Entry point [DO NOT EDIT].
def main():
    n = int(sys.argv[1])
    stdio.writeln(_sumOfInts(n))


# Returns the sum 1 + 2 + ... + n.
def _sumOfInts(n):
    # Base case.
    if n == 1:
        return 1
    # Recursive step.
    return n + _sumOfInts(n - 1)


if __name__ == "__main__":
    main()
