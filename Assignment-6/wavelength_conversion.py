# Engineering Chemistry BT-101
# Assignment 6: Wavelength to Frequency Conversion
# Name: Anshita Kumari
# Branch: CSE
# Section: A

print("==========================================")
print("   WAVELENGTH TO FREQUENCY CONVERTER")
print("==========================================")

# Speed of light in metres per second
c = 3 * 10**8

# Input wavelength in micrometres
wavelength = float(input("Enter wavelength in micrometres: "))

if wavelength <= 0:
    print("Error: Wavelength must be greater than zero.")

else:
    # Convert micrometres into metres
    wavelength_m = wavelength * 10**-6

    # Calculate frequency
    frequency = c / wavelength_m

    # Calculate wavenumber in cm^-1
    wavelength_cm = wavelength * 10**-4
    wavenumber = 1 / wavelength_cm

    print("\n---------- RESULTS ----------")
    print(f"Wavelength: {wavelength} micrometres")
    print(f"Frequency: {frequency:.4e} Hz")
    print(f"Wavenumber: {wavenumber:.2f} cm^-1")

    print("-----------------------------")
