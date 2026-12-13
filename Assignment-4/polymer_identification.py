# Engineering Chemistry BT-101
# Assignment 4: Polymer Classification and Identification
# Name: Anshita Kumari
# Branch: CSE
# Section: A

print("=" * 55)
print("       POLYMER CLASSIFICATION AND IDENTIFICATION")
print("=" * 55)

polymers = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "type": "Thermoplastic",
        "monomers": "Vinyl Chloride",
        "properties": "Lightweight, durable, chemical and corrosion resistant.",
        "applications": "Pipes, cable insulation, flooring and water tanks.",
        "biodegradable": False
    },

    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate)",
        "type": "Thermoplastic",
        "monomers": "Methyl Methacrylate",
        "properties": "Transparent, lightweight, weather resistant and rigid.",
        "applications": "Aircraft windows, lenses, signs and protective screens.",
        "biodegradable": False
    },

    "teflon": {
        "name": "Teflon (PTFE)",
        "type": "Thermoplastic",
        "monomers": "Tetrafluoroethylene",
        "properties": "Non-stick, heat resistant and chemically inert.",
        "applications": "Non-stick cookware, chemical pipes and electrical insulation.",
        "biodegradable": False
    },

    "nylon-6": {
        "name": "Nylon-6",
        "type": "Thermoplastic",
        "monomers": "Caprolactam",
        "properties": "Strong, tough, abrasion resistant and flexible.",
        "applications": "Textiles, ropes, gears and engineering components.",
        "biodegradable": False
    },

    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "monomers": "Hexamethylenediamine and Adipic Acid",
        "properties": "High strength, heat resistance and durability.",
        "applications": "Automobile parts, textiles, bearings and machine components.",
        "biodegradable": False
    },

    "polyester": {
        "name": "Polyester (PET)",
        "type": "Thermoplastic",
        "monomers": "Ethylene Glycol and Terephthalic Acid",
        "properties": "Strong, lightweight, wrinkle resistant and durable.",
        "applications": "Clothing, packaging bottles, films and fibres.",
        "biodegradable": False
    },

    "phenol-formaldehyde": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "type": "Thermosetting",
        "monomers": "Phenol and Formaldehyde",
        "properties": "Hard, heat resistant, rigid and good electrical insulator.",
        "applications": "Electrical switches, plugs, handles and laminates.",
        "biodegradable": False
    },

    "urea-formaldehyde": {
        "name": "Urea-Formaldehyde Resin",
        "type": "Thermosetting",
        "monomers": "Urea and Formaldehyde",
        "properties": "Hard, rigid, scratch resistant and good adhesive.",
        "applications": "Plywood, particle boards, adhesives and furniture.",
        "biodegradable": False
    },

    "buna-n": {
        "name": "Buna-N",
        "type": "Elastomer (Synthetic Rubber)",
        "monomers": "1,3-Butadiene and Acrylonitrile",
        "properties": "Oil resistant, flexible and abrasion resistant.",
        "applications": "Oil seals, fuel hoses, gaskets and gloves.",
        "biodegradable": False
    },

    "buna-s": {
        "name": "Buna-S",
        "type": "Elastomer (Synthetic Rubber)",
        "monomers": "1,3-Butadiene and Styrene",
        "properties": "Good abrasion resistance, toughness and elasticity.",
        "applications": "Tyres, footwear soles, conveyor belts and rubber goods.",
        "biodegradable": False
    },

    "pla": {
        "name": "PLA (Polylactic Acid)",
        "type": "Biodegradable Thermoplastic",
        "monomers": "Lactic Acid",
        "properties": "Biodegradable, compostable under suitable conditions and lightweight.",
        "applications": "Packaging, disposable products and 3D printing.",
        "biodegradable": True
    },

    "phb": {
        "name": "PHB (Polyhydroxybutyrate)",
        "type": "Biodegradable Thermoplastic",
        "monomers": "3-Hydroxybutyrate",
        "properties": "Biodegradable, biocompatible and water resistant.",
        "applications": "Medical materials, packaging and agricultural products.",
        "biodegradable": True
    }
}

while True:
    print("\nAVAILABLE POLYMERS")
    print("-" * 40)

    for polymer in polymers:
        print("-", polymer.upper())

    print("- BIODEGRADABLE")
    print("- EXIT")

    choice = input("\nEnter polymer name: ").strip().lower()

    if choice == "exit":
        print("\nThank you for using Polymer Identification System!")
        break

    elif choice == "biodegradable":
        print("\nBIODEGRADABLE POLYMERS")
        for polymer, details in polymers.items():
            if details["biodegradable"]:
                print("-", details["name"])

    elif choice in polymers:
        data = polymers[choice]

        print("\n" + "=" * 50)
        print("POLYMER IDENTIFICATION RESULT")
        print("=" * 50)

        print("Name:", data["name"])
        print("Classification:", data["type"])
        print("Monomer(s):", data["monomers"])
        print("Important Properties:", data["properties"])
        print("Engineering Applications:", data["applications"])

        if data["biodegradable"]:
            print("Biodegradable: Yes")
        else:
            print("Biodegradable: No (not generally considered biodegradable)")

    else:
        print("\nInvalid choice! Please enter a polymer from the list.")
