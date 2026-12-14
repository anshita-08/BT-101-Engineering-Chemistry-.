# Engineering Chemistry BT-101
# Assignment 8: IR Functional Group Identification
# Name: Anshita Kumari
# Branch: CSE
# Section: A

# IR absorption frequency ranges
functional_groups = {
    "C=O (Carbonyl)": (1650, 1750),
    "O-H (Hydroxyl)": (3200, 3600),
    "C-H (Alkane)": (2850, 3000)
}

print("==========================================")
print("    IR FUNCTIONAL GROUP IDENTIFICATION")
print("==========================================")

while True:
    print("\nMENU")
    print("1. Identify Functional Group")
    print("2. Display Available Functional Groups")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        peak = float(input("Enter IR peak value (cm^-1): "))

        if peak <= 0:
            print("Error: Enter a valid positive peak value.")

        else:
            found = False

            for group, frequency_range in functional_groups.items():
                lower, upper = frequency_range

                if lower <= peak <= upper:
                    print("\nProbable Functional Group:", group)
                    print("Absorption Range:", lower, "-", upper, "cm^-1")
                    found = True

            if not found:
                print("\nNo matching functional group found in the database.")

    elif choice == "2":
        print("\nAVAILABLE FUNCTIONAL GROUPS")

        for group, frequency_range in functional_groups.items():
            print(group, ":", frequency_range[0], "-", frequency_range[1], "cm^-1")

    elif choice == "3":
        print("\nThank you for using the program!")
        break

    else:
        print("\nInvalid choice! Please enter 1, 2, or 3.")
