# Engineering Chemistry BT-101
# Assignment 3: Lubricants and Their Properties
# Name: Anshita Kumari
# Branch: CSE
# Section: A

print("======================================")
print("   LUBRICANT PROPERTY CALCULATOR")
print("======================================")


# Function to calculate lubricant properties

def lubricant():

    print("\nEnter Lubricant Details")

    v40 = float(input("Enter viscosity at 40 degree C: "))
    v100 = float(input("Enter viscosity at 100 degree C: "))

    if v40 <= 0 or v100 <= 0:
        print("Viscosity values must be positive.")
        return None

    ratio = v40 / v100

    print("\nViscosity Ratio:", round(ratio, 2))

    print("\nEnter reference values from ASTM VI table")
    L = float(input("Enter L value: "))
    H = float(input("Enter H value: "))

    if L <= 0 or H <= 0 or L == H:
        print("Invalid reference values.")
        return None

    # Viscosity Index calculation

    if v40 <= H:
        import math
        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        VI = ((10 ** N - 1) / 0.00715) + 100

    else:
        VI = ((L - v40) / (L - H)) * 100

    print("Viscosity Index (VI):", round(VI, 2))

    # Flash and Fire Point

    flash = float(input("\nEnter Flash Point (degree C): "))
    fire = float(input("Enter Fire Point (degree C): "))

    if fire > flash:
        print("Fire point is higher than flash point.")
    else:
        print("Invalid: Fire point should be higher than flash point.")

    # Cloud and Pour Point

    cloud = float(input("\nEnter Cloud Point (degree C): "))
    pour = float(input("Enter Pour Point (degree C): "))

    print("Cloud Point:", cloud, "degree C")
    print("Pour Point:", pour, "degree C")

    return VI


# Main Program

print("\nLUBRICANT 1")
vi1 = lubricant()

print("\nLUBRICANT 2")
vi2 = lubricant()

# Comparison

print("\n======================================")
print("       LUBRICANT COMPARISON")
print("======================================")

if vi1 is not None and vi2 is not None:

    if vi1 > vi2:
        print("Lubricant 1 has a higher Viscosity Index.")

    elif vi2 > vi1:
        print("Lubricant 2 has a higher Viscosity Index.")

    else:
        print("Both lubricants have equal Viscosity Index.")

print("\nThank you for using the program!")
