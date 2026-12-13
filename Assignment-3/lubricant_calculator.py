# Engineering Chemistry BT-101
# Assignment 3: Lubricants and Their Properties
# Name: Anshita Kumari
# Branch: CSE
# Section: A

import math

print("======================================")
print("     LUBRICANT PROPERTY CALCULATOR")
print("======================================")


def lubricant():

    print("\nEnter Lubricant Details")

    v40 = float(input("Enter viscosity at 40 degree C (cSt): "))
    v100 = float(input("Enter viscosity at 100 degree C (cSt): "))

    if v40 <= 0 or v100 <= 1:
        print("Invalid viscosity values.")
        return None

    ratio = v40 / v100

    print("\nViscosity Ratio:", round(ratio, 2))

    print("\nEnter ASTM reference values")
    L = float(input("Enter L value: "))
    H = float(input("Enter H value: "))

    if L <= H or H <= 0:
        print("Invalid ASTM reference values.")
        return None

    # Viscosity Index Calculation

    if v40 >= H:

        VI = ((L - v40) / (L - H)) * 100

    else:

        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)

        VI = ((10 ** N - 1) / 0.00715) + 100

    print("Viscosity Index (VI):", round(VI, 2))

    # Flash Point and Fire Point

    flash = float(input("\nEnter Flash Point (degree C): "))
    fire = float(input("Enter Fire Point (degree C): "))

    if fire > flash:
        print("Fire point is higher than flash point.")
    else:
        print("Fire point should be higher than flash point.")

    # Cloud Point and Pour Point

    cloud = float(input("\nEnter Cloud Point (degree C): "))
    pour = float(input("Enter Pour Point (degree C): "))

    print("Cloud Point:", cloud, "degree C")
    print("Pour Point:", pour, "degree C")

    return VI


# Comparing Two Lubricants

print("\n========== LUBRICANT 1 ==========")
vi1 = lubricant()

print("\n========== LUBRICANT 2 ==========")
vi2 = lubricant()

print("\n========== COMPARISON ==========")

if vi1 is not None and vi2 is not None:

    if vi1 > vi2:
        print("Lubricant 1 has a higher Viscosity Index.")

    elif vi2 > vi1:
        print("Lubricant 2 has a higher Viscosity Index.")

    else:
        print("Both lubricants have equal Viscosity Index.")

print("\nThank you for using the program!")