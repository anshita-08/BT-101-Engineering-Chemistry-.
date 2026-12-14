# Engineering Chemistry BT-101
# Assignment 3: Lubricants and Their Properties
# Name: Anshita Kumari
# Branch: CSE
# Section: A

import math

print("==========================================")
print("       LUBRICANT PROPERTY CALCULATOR")
print("==========================================")


def lubricant():

    name = input("\nEnter Lubricant Name: ")

    print("\nEnter Lubricant Details")

    # 1. Accepting kinematic viscosity
    v40 = float(input("Enter viscosity at 40 degree C (cSt): "))
    v100 = float(input("Enter viscosity at 100 degree C (cSt): "))

    if v40 <= 0 or v100 < 2:
        print("Invalid viscosity values.")
        return None

    # 2. Calculating viscosity ratio
    ratio = v40 / v100

    print("\nViscosity Ratio:", round(ratio, 2))

    # 3. Viscosity Index calculation using ASTM D2270

    print("\nEnter ASTM reference values for the given")
    print("viscosity at 100 degree C.")

    L = float(input("Enter ASTM L value: "))
    H = float(input("Enter ASTM H value: "))

    if L <= H or H <= 0:
        print("Invalid ASTM reference values.")
        return None

    if v40 >= H:
        VI = ((L - v40) / (L - H)) * 100

    else:
        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        VI = ((10 ** N - 1) / 0.00715) + 100

    print("Viscosity Index (VI):", round(VI, 2))

    # 4 and 5. Flash Point and Fire Point

    flash = float(input("\nEnter Flash Point (degree C): "))
    fire = float(input("Enter Fire Point (degree C): "))

    if fire > flash:
        print("Fire point is higher than flash point.")
    else:
        print("Fire point should be higher than flash point.")

    # 6. Cloud Point and Pour Point

    cloud = float(input("\nEnter Cloud Point (degree C): "))
    pour = float(input("Enter Pour Point (degree C): "))

    print("\nCloud Point:", cloud, "degree C")
    print("Pour Point:", pour, "degree C")

    return name, VI


# Main Program: Comparing Two Lubricants

print("\n========== LUBRICANT 1 ==========")
result1 = lubricant()

print("\n========== LUBRICANT 2 ==========")
result2 = lubricant()

# Comparing Viscosity Indices

print("\n==========================================")
print("          LUBRICANT COMPARISON")
print("==========================================")

if result1 is not None and result2 is not None:

    name1, vi1 = result1
    name2, vi2 = result2

    print(name1, "VI:", round(vi1, 2))
    print(name2, "VI:", round(vi2, 2))

    if vi1 > vi2:
        print(name1, "has a higher Viscosity Index.")

    elif vi2 > vi1:
        print(name2, "has a higher Viscosity Index.")

    else:
        print("Both lubricants have equal Viscosity Index.")

else:
    print("Comparison could not be completed due to invalid data.")

print("\nThank you for using the program!")