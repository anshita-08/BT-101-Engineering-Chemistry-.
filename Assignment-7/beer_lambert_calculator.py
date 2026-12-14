# Engineering Chemistry BT-101
# Assignment 7: Beer-Lambert Law Calculator
# Name: Anshita Kumari
# Branch: CSE
# Section: A

print("==========================================")
print("     BEER-LAMBERT LAW CALCULATOR")
print("          UV SPECTROSCOPY")
print("==========================================")

# Taking inputs
absorbance = float(input("Enter absorbance (A): "))
molar_absorptivity = float(input("Enter molar absorptivity (epsilon): "))
path_length = float(input("Enter path length (cm): "))

# Checking valid values
if absorbance < 0 or molar_absorptivity <= 0 or path_length <= 0:
    print("\nError: Enter valid positive values.")
else:
    # Beer-Lambert Law: A = epsilon * c * l
    concentration = absorbance / (molar_absorptivity * path_length)

    print("\n---------- RESULTS ----------")
    print(f"Absorbance: {absorbance}")
    print(f"Molar Absorptivity: {molar_absorptivity}")
    print(f"Path Length: {path_length} cm")
    print(f"Concentration: {concentration:.6f} mol/L")
    print("-----------------------------")
