def run_gram_stain():
    print("\n--- PHASE 2: GRAM'S STAIN CHARACTERISTICS OF PATHOGEN ---")
    print("Please provide the following information about the pathogen based on Gram's stain characteristics.")

    while True:
        gram_reaction = input(
            "Is the pathogen Gram-positive or Gram-negative? (Enter 'positive' or 'negative'): ").strip().lower()
        if gram_reaction in ["positive", "negative"]:
            break
        print("Invalid Gram reaction input. Please enter 'positive' or 'negative'.")

    while True:
        cell_shape = input(
            "What is the shape of the pathogen's cells? (Enter 'cocci', 'bacilli', or 'spirilla'): ").strip().lower()
        if cell_shape in ["cocci", "bacilli", "spirilla"]:
            break
        print("Invalid cell shape input. Please enter 'cocci', 'bacilli', or 'spirilla'.")

    while True:
        cell_arrangement = input(
            "How are the cells arranged? (Enter 'clusters', 'chains', or 'pairs'): ").strip().lower()
        if cell_arrangement in ["clusters", "chains", "pairs"]:
            break
        print(
            "Invalid cell arrangement input. Please enter 'clusters', 'chains', or 'pairs'.")

    if gram_reaction == "positive":
        if cell_shape == "cocci":
            if cell_arrangement == "clusters":
                print("\nThe pathogen is likely Staphylococcus spp.")
            elif cell_arrangement == "chains":
                print("\nThe pathogen is likely Streptococcus spp.")
            elif cell_arrangement == "pairs":
                print(
                    "\nThe pathogen is likely Streptococcus spp. (including S. pneumoniae) or Enterococcus spp.")
        elif cell_shape == "bacilli":
            if cell_arrangement == "chains":
                print(
                    "\nThe pathogen is likely a chain-forming Gram-positive bacillus such as Bacillus spp.")
            elif cell_arrangement == "pairs":
                print(
                    "\nThe pathogen may represent Listeria monocytogenes or a coryneform bacillus.")
            elif cell_arrangement == "clusters":
                print(
                    "\nGram-positive rods are usually seen singly or in chains; clusters are atypical.")
        elif cell_shape == "spirilla":
            print(
                "\nGram-positive bacteria are not typically spiral-shaped. Please re-evaluate the Gram stain.")
    else:
        if cell_shape == "cocci":
            if cell_arrangement == "pairs":
                print(
                    "\nThe pathogen is likely Neisseria spp. or Moraxella catarrhalis.")
            elif cell_arrangement == "chains":
                print(
                    "\nGram-negative cocci rarely form true chains; verify the Gram reaction and morphology.")
            elif cell_arrangement == "clusters":
                print(
                    "\nGram-negative cocci in clusters are unusual; verify the Gram reaction and morphology.")
        elif cell_shape == "bacilli":
            if cell_arrangement == "chains":
                print("\nThe pathogen may be an Enterobacteriaceae organism such as Escherichia coli, Klebsiella spp., or Enterobacter spp.")
            elif cell_arrangement == "pairs":
                print(
                    "\nThe pathogen may be Acinetobacter spp. or another Gram-negative coccobacillus.")
            elif cell_arrangement == "clusters":
                print(
                    "\nGram-negative rods are usually single or in short chains; clusters are atypical.")
        elif cell_shape == "spirilla":
            print("\nThe pathogen is likely Helicobacter pylori, Campylobacter spp., or another curved/spiral Gram-negative bacillus.")

    return gram_reaction, cell_shape, cell_arrangement


if __name__ == "__main__":
    run_gram_stain()
