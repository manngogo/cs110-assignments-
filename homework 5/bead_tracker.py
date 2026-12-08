import math
import stdio
import sys
from blob_finder import BlobFinder
from picture import Picture
#imported to use

# Entry point
def main():
    pixels = int(sys.argv[1])
    tau = float(sys.argv[2])
    delta = float(sys.argv[3])
    # Beads in the first frame.
    previous = BlobFinder(Picture(sys.argv[4]), tau).getBeads(pixels)
    for k in range(5, len(sys.argv)):
        current = BlobFinder(Picture(sys.argv[k]), tau).getBeads(pixels)
        # Separate the results of consecutive frame pairs with a blank line.
        if k > 5:
            stdio.writeln()
        # Match each current bead with the closest bead in the previous frame.
        for bead in current:
            shortest = math.inf
            for other in previous:
                shortest = min(shortest, bead.distanceTo(other))
            # A larger distance means the bead has no match.
            if shortest <= delta:
                stdio.writef("%.4f\n", shortest)
        previous = current


if __name__ == "__main__":
    main()