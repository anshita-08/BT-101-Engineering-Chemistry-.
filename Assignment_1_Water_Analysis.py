# Engineering Chemistry BT-101
# Assignment 1: Water Quality Analysis

print("======================================")
print("       WATER QUALITY ANALYSIS")
print("======================================")

# Taking input from the user

S = float(input("Enter volume of water sample (mL): "))
V = float(input("Enter volume of EDTA consumed (mL): "))
M = float(input("Enter molarity of EDTA: "))

# Calculating total hardness

if S <= 0 or V < 0 or M <= 0:
    print("Invalid input! Please enter valid values.")

else:
    hardness = (V * M * 100000) / S

    print("\nTotal Hardness:", round(hardness, 2), "mg/L as CaCO3")

    # Classifying water hardness

    if hardness < 60:
        print("Category: Soft Water")

    elif hardness < 120:
        print("Category: Moderately Hard Water")

    elif hardness < 180:
        print("Category: Hard Water")

    else:
        print("Category: Very Hard Water")

    # Additional Task

    print("\n--- Hardness Contribution ---")

    temporary = float(input("Enter temporary hardness (mg/L): "))
    permanent = float(input("Enter permanent hardness (mg/L): "))

    total = temporary + permanent

    if temporary < 0 or permanent < 0 or total <= 0:
        print("Invalid hardness values.")

    else:
        temp_percent = (temporary / total) * 100
        perm_percent = (permanent / total) * 100

        print("Temporary Hardness:", round(temp_percent, 2), "%")
        print("Permanent Hardness:", round(perm_percent, 2), "%")

print("\nThank you for using this program!")
