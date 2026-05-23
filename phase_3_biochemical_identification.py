import sys


def get_yes_no_input(prompt):
    while True:
        response = input(prompt).strip().lower()
        if response in ["yes", "no"]:
            return response == "yes"
        print("Invalid input. Please enter 'yes' or 'no'.")


def test_gram_positive_cocci(cell_arrangement):
    print("\n--- GRAM-POSITIVE COCCI IDENTIFICATION ---")
    print("CLSI Protocol: Primary tests include Catalase, Coagulase, PYR, and Optochin.\n")

    catalase = get_yes_no_input("Catalase test positive? (yes/no): ")
    if catalase:
        print("\n>>> Preliminary identification: Staphylococcus spp. (Catalase positive)")
        coagulase = get_yes_no_input("Coagulase test positive? (yes/no): ")
        if coagulase:
            print("\nConfirmed identification: Staphylococcus aureus")
        else:
            print("\nConfirmed identification: Coagulase-negative Staphylococcus (CoNS)")
    else:
        print("\n>>> Preliminary identification: Streptococcus spp. or Enterococcus spp. (Catalase negative)")
        pyr = get_yes_no_input("PYR test positive? (yes/no): ")
        if pyr:
            print("\nConfirmed identification: Enterococcus spp.")
        else:
            optochin = get_yes_no_input("Optochin test positive? (yes/no): ")
            if optochin:
                print("\nConfirmed identification: Streptococcus pneumoniae")
            else:
                bile_esculin = get_yes_no_input(
                    "Bile-esculin test positive? (yes/no): ")
                if bile_esculin:
                    print(
                        "\nConfirmed identification: Group D Streptococcus (likely S. bovis or S. gallolyticus)")
                else:
                    bacitracin = get_yes_no_input(
                        "Bacitracin test positive? (yes/no): ")
                    if bacitracin:
                        print(
                            "\nConfirmed identification: Streptococcus pyogenes (Group A Streptococcus)")
                    else:
                        print(
                            "\nConfirmed identification: Streptococcus agalactiae (Group B Streptococcus)")


def test_gram_positive_bacilli(cell_arrangement):
    print("\n--- GRAM-POSITIVE BACILLI IDENTIFICATION ---")
    print("CLSI Protocol: Primary tests include Catalase, Motility, and Gram stain morphology.\n")

    catalase = get_yes_no_input("Catalase test positive? (yes/no): ")
    if catalase:
        print("\n>>> Preliminary identification: Bacillus spp. (Catalase positive)")
        motility = get_yes_no_input("Motility positive? (yes/no): ")
        if motility:
            print(
                "\nConfirmed identification: Bacillus subtilis or another motile Bacillus species")
        else:
            print(
                "\nConfirmed identification: Bacillus anthracis or Bacillus cereus (non-motile)")
    else:
        motility = get_yes_no_input(
            "Motility positive at room temperature (25°C)? (yes/no): ")
        if motility:
            print("\nConfirmed identification: Listeria monocytogenes")
        else:
            fermentation = get_yes_no_input(
                "Glucose fermentation positive? (yes/no): ")
            if fermentation:
                print("\nConfirmed identification: Corynebacterium diphtheriae")
            else:
                print("\nConfirmed identification: Corynebacterium spp.")


def test_gram_negative_cocci():
    print("\n--- GRAM-NEGATIVE COCCI IDENTIFICATION ---")
    print("CLSI Protocol: Primary tests include Oxidase, Glucose fermentation, and Maltose fermentation.\n")

    oxidase = get_yes_no_input("Oxidase test positive? (yes/no): ")
    if oxidase:
        print("\n>>> Preliminary identification: Neisseria spp. (Oxidase positive)")
        glucose = get_yes_no_input("Glucose fermentation positive? (yes/no): ")
        if glucose:
            maltose = get_yes_no_input(
                "Maltose fermentation positive? (yes/no): ")
            if maltose:
                print("\nConfirmed identification: Neisseria meningitidis")
            else:
                print("\nConfirmed identification: Neisseria gonorrhoeae")
    else:
        print("\nConfirmed identification: Moraxella catarrhalis")


def test_gram_negative_bacilli(cell_arrangement):
    print("\n--- GRAM-NEGATIVE BACILLI IDENTIFICATION ---")
    print("CLSI Protocol: Primary tests include Oxidase, Glucose fermentation, and Lactose fermentation.\n")

    oxidase = get_yes_no_input("Oxidase test positive? (yes/no): ")
    if oxidase:
        print("\n>>> Preliminary identification: Non-fermenting Gram-negative bacillus (Oxidase positive)")
        motility = get_yes_no_input("Motility positive? (yes/no): ")
        if motility:
            print("\nConfirmed identification: Pseudomonas aeruginosa")
        else:
            print(
                "\nConfirmed identification: Acinetobacter baumannii or another Acinetobacter spp.")
    else:
        print("\n>>> Preliminary identification: Enterobacteriaceae (Oxidase negative, fermenters)")
        glucose = get_yes_no_input("Glucose fermentation positive? (yes/no): ")
        if not glucose:
            print(
                "\n>>> Warning: Enterobacteriaceae typically ferment glucose. Please verify results.")
            return
        lactose = get_yes_no_input("Lactose fermentation positive? (yes/no): ")
        indole = get_yes_no_input("Indole production positive? (yes/no): ")
        if lactose and indole:
            print("\nConfirmed identification: Escherichia coli")
        elif lactose and not indole:
            citrate = get_yes_no_input(
                "Citrate utilization positive? (yes/no): ")
            if citrate:
                print("\nConfirmed identification: Klebsiella pneumoniae")
            else:
                print("\nConfirmed identification: Enterobacter spp.")
        else:
            urease = get_yes_no_input("Urease production positive? (yes/no): ")
            if urease:
                print("\nConfirmed identification: Proteus spp.")
            else:
                citrate = get_yes_no_input(
                    "Citrate utilization positive? (yes/no): ")
                if citrate:
                    print("\nConfirmed identification: Salmonella spp.")
                else:
                    print("\nConfirmed identification: Shigella spp.")


def test_gram_negative_spirilla():
    print("\n--- GRAM-NEGATIVE SPIRILLA/CURVED BACILLI IDENTIFICATION ---")
    print("CLSI Protocol: Primary tests include Oxidase, Catalase, Motility, and Urease.\n")

    oxidase = get_yes_no_input("Oxidase test positive? (yes/no): ")
    urease = get_yes_no_input("Urease test positive? (yes/no): ")
    if oxidase and urease:
        print("\nConfirmed identification: Helicobacter pylori")
    elif oxidase and not urease:
        print("\nConfirmed identification: Campylobacter spp.")
    else:
        print("\nConfirmed identification: Other Gram-negative curved bacillus")
        print("Possible species: Vibrio spp., Arcobacter spp.")


def run_biochemical_identification(gram_reaction, cell_shape, cell_arrangement):
    print("\n--- PHASE 3: BACTERIAL BIOCHEMICAL IDENTIFICATION ---")
    print("Routing biochemical tests using Phase 2 Gram stain data.\n")

    if gram_reaction == "positive" and cell_shape == "cocci":
        test_gram_positive_cocci(cell_arrangement)
    elif gram_reaction == "positive" and cell_shape == "bacilli":
        test_gram_positive_bacilli(cell_arrangement)
    elif gram_reaction == "negative" and cell_shape == "cocci":
        test_gram_negative_cocci()
    elif gram_reaction == "negative" and cell_shape == "bacilli":
        test_gram_negative_bacilli(cell_arrangement)
    elif gram_reaction == "negative" and cell_shape == "spirilla":
        test_gram_negative_spirilla()
    else:
        print("\nUnable to route biochemical identification with the supplied Gram stain data.")


if __name__ == "__main__":
    print("\nEnter Gram stain data to run biochemical identification.")
    import phase_2_gram_stain as gram_module

    gram_reaction, cell_shape, cell_arrangement = gram_module.run_gram_stain()
    run_biochemical_identification(gram_reaction, cell_shape, cell_arrangement)
