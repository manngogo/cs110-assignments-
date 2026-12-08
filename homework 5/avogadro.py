import math
import stdio
#imported to use

# Entry point.
def main():
    DT = 0.5                 # seconds between frames
    METERS_PER_PIXEL = 0.175e-6
    T = 297.0                # absolute temperature (K)
    ETA = 9.135e-4           # viscosity of water (N s / m^2)
    RHO = 0.5e-6             # bead radius (m)
    R = 8.31457              # universal gas constant (J / (K mol))

    # Sum the squared radial displacements, converted to meters.
    displacements = stdio.readAllFloats()
    total = 0.0
    for r in displacements:
        total += (r * METERS_PER_PIXEL) ** 2
    variance = total / (2 * len(displacements))
    D = variance / (2 * DT)                 # self-diffusion constant
    k = 6 * math.pi * D * ETA * RHO / T     # Boltzmann constant
    stdio.writef("%e\n", R / k)             # Avogadro's constant


if __name__ == "__main__":
    main()