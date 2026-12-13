# Engineering Chemistry BT-101
# Assignment 2: Boiler Water Treatment and Softening
# Name: Anshita Kumari
# Branch: CSE
# Section: A

print("====================================")
print(" BOILER WATER TREATMENT PROGRAM")
print("====================================")

# Lime-Soda Process Calculation

print("\nLIME-SODA PROCESS CALCULATION")

volume = float(input("Enter volume of water (in litres): "))
calcium = float(input("Enter calcium hardness (mg/L as CaCO3): "))
magnesium = float(input("Enter magnesium hardness (mg/L as CaCO3): "))

# Calculating lime and soda requirements

lime = (74 / 100) * (calcium + 2 * magnesium)
soda = (106 / 100) * (calcium + magnesium)

lime_required = lime * volume / 1000
soda_required = soda * volume / 1000

total = lime_required + soda_required

print("\n------ CALCULATION RESULTS ------")
print("Lime Required:", round(lime_required, 2), "grams")
print("Soda Required:", round(soda_required, 2), "grams")
print("Total Chemical Required:", round(total, 2), "grams")


# Menu-driven Water Softening Methods

while True:

    print("\n====================================")
    print(" WATER SOFTENING METHODS")
    print("====================================")

    print("1. Lime-Soda Process")
    print("2. Zeolite Process")
    print("3. Ion Exchange Process")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":

        print("\nLIME-SODA PROCESS")
        print("Working Principle:")
        print("Lime and soda are added to hard water.")
        print("They convert calcium and magnesium salts")
        print("into insoluble precipitates.")

        print("\nAdvantages:")
        print("1. Economical for large-scale treatment.")
        print("2. Removes temporary and permanent hardness.")
        print("3. Removes some other impurities.")

    elif choice == "2":

        print("\nZEOLITE PROCESS")
        print("Working Principle:")
        print("Sodium zeolite exchanges sodium ions")
        print("with calcium and magnesium ions.")

        print("\nAdvantages:")
        print("1. Simple and easy to operate.")
        print("2. Requires less space.")
        print("3. Can be regenerated using common salt.")

    elif choice == "3":

        print("\nION EXCHANGE PROCESS")
        print("Working Principle:")
        print("Ion exchange resins remove dissolved ions")
        print("from water.")

        print("\nAdvantages:")
        print("1. Produces highly pure water.")
        print("2. Removes dissolved salts.")
        print("3. Suitable for boiler feed water.")

    elif choice == "4":

        print("\nThank you for using the program!")
        break

    else:

        print("\nInvalid choice! Please enter 1, 2, 3 or 4.")
