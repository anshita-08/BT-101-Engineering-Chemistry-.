```python
# Engineering Chemistry BT-101
# Assignment 5: Periodic Properties and Electronic Configuration
# Name: Anshita Kumari
# Branch: CSE
# Section: A

elements = {
    1: ("Hydrogen", "H"),
    2: ("Helium", "He"),
    3: ("Lithium", "Li"),
    4: ("Beryllium", "Be"),
    5: ("Boron", "B"),
    6: ("Carbon", "C"),
    7: ("Nitrogen", "N"),
    8: ("Oxygen", "O"),
    9: ("Fluorine", "F"),
    10: ("Neon", "Ne"),
    11: ("Sodium", "Na"),
    12: ("Magnesium", "Mg"),
    13: ("Aluminium", "Al"),
    14: ("Silicon", "Si"),
    15: ("Phosphorus", "P"),
    16: ("Sulfur", "S"),
    17: ("Chlorine", "Cl"),
    18: ("Argon", "Ar"),
    19: ("Potassium", "K"),
    20: ("Calcium", "Ca"),
    21: ("Scandium", "Sc"),
    22: ("Titanium", "Ti"),
    23: ("Vanadium", "V"),
    24: ("Chromium", "Cr"),
    25: ("Manganese", "Mn"),
    26: ("Iron", "Fe"),
    27: ("Cobalt", "Co"),
    28: ("Nickel", "Ni"),
    29: ("Copper", "Cu"),
    30: ("Zinc", "Zn"),
    31: ("Gallium", "Ga"),
    32: ("Germanium", "Ge"),
    33: ("Arsenic", "As"),
    34: ("Selenium", "Se"),
    35: ("Bromine", "Br"),
    36: ("Krypton", "Kr")
}

# Aufbau filling order
orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6),
    ("3s", 2), ("3p", 6), ("4s", 2),
    ("3d", 10), ("4p", 6)
]

def get_configuration(atomic_number):
    remaining = atomic_number
    configuration = []

    for orbital, capacity in orbitals:
        if remaining <= 0:
            break

        electrons = min(remaining, capacity)
        configuration.append(orbital + str(electrons))
        remaining -= electrons

    # Ground-state exceptions
    if atomic_number == 24:
        configuration = [
            "1s2", "2s2", "2p6", "3s2",
            "3p6", "4s1", "3d5"
        ]

    elif atomic_number == 29:
        configuration = [
            "1s2", "2s2", "2p6", "3s2",
            "3p6", "4s1", "3d10"
        ]

    return " ".join(configuration)


def get_period(atomic_number):
    if atomic_number <= 2:
        return 1
    elif atomic_number <= 10:
        return 2
    elif atomic_number <= 18:
        return 3
    elif atomic_number <= 36:
        return 4


def get_block(atomic_number):
    if atomic_number in [1, 3, 4, 11, 12, 19, 20]:
        return "s-block"
    elif atomic_number in [5, 6, 7, 8, 9, 10, 13, 14, 15,
                           16, 17, 18, 31, 32, 33, 34, 35, 36]:
        return "p-block"
    else:
        return "d-block"


def get_valence_electrons(atomic_number):
    if atomic_number == 2:
        return 2

    if atomic_number <= 20:
        configuration = get_configuration(atomic_number)
        shell_electrons = {}

        import re
        for orbital, electrons in re.findall(r"(\d+)[spdf](\d+)", configuration):
            shell = int(orbital)
            shell_electrons[shell] = shell_electrons.get(shell, 0) + int(electrons)

        return shell_electrons[max(shell_electrons)]

    # For transition elements, include outer s and d electrons
    if atomic_number <= 30:
        config = get_configuration(atomic_number)
        import re
        electrons = re.findall(r"(\d+)[spdf](\d+)", config)
        return sum(int(e) for n, e in electrons if int(n) >= 3)

    # For p-block elements in period 4
    return atomic_number - 28


def get_classification(atomic_number):
    if atomic_number in [1, 2]:
        return "Representative element"
    elif 21 <= atomic_number <= 30:
        return "Transition element"
    else:
        return "Representative element"


def display_element(atomic_number):
    name, symbol = elements[atomic_number]

    print("\n" + "=" * 45)
    print("ELECTRONIC CONFIGURATION DETAILS")
    print("=" * 45)

    print("Element:", name)
    print("Symbol:", symbol)
    print("Atomic Number:", atomic_number)
    print("Electronic Configuration:", get_configuration(atomic_number))
    print("Period:", get_period(atomic_number))
    print("Block:", get_block(atomic_number))
    print("Valence Electrons:", get_valence_electrons(atomic_number))
    print("Classification:", get_classification(atomic_number))


def display_first_20():
    print("\nDATABASE OF FIRST 20 ELEMENTS")
    print("-" * 85)
    print("{:<8} {:<15} {:<8} {:<35} {:<10}".format(
        "Atomic No.", "Element", "Symbol", "Configuration", "Valence e-"
    ))
    print("-" * 85)

    for atomic_number in range(1, 21):
        name, symbol = elements[atomic_number]
        print("{:<8} {:<15} {:<8} {:<35} {:<10}".format(
            atomic_number,
            name,
            symbol,
            get_configuration(atomic_number),
            get_valence_electrons(atomic_number)
        ))


while True:
    print("\n" + "=" * 50)
    print("ELECTRONIC CONFIGURATION AND PERIODIC PROPERTIES")
    print("=" * 50)
    print("1. Find properties using atomic number")
    print("2. Display database of first 20 elements")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        try:
            atomic_number = int(input("Enter atomic number (1-36): "))

            if atomic_number in elements:
                display_element(atomic_number)
            else:
                print("Invalid atomic number! Enter a number from 1 to 36.")

        except ValueError:
            print("Please enter a valid whole number.")

    elif choice == "2":
        display_first_20()

    elif choice == "3":
        print("\nThank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
```
