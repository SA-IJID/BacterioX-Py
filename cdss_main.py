from phase_1_colonial_morphology import run_colonial_morphology
from phase_2_gram_stain import run_gram_stain
from phase_3_biochemical_identification import run_biochemical_identification


def main():
    print("=" * 70)
    print("  CLINICAL DECISION SUPPORT SYSTEM (CDSS) FOR BACTERIOLOGY  ")
    print("=" * 70)

    while True:
        try:
            patient_id = int(input("Enter Patient ID: ").strip())
            break
        except ValueError:
            print("Invalid Patient ID. Please enter a numeric value.")

    patient_name = input("Enter Patient Name: ").strip()

    prelim_id = run_colonial_morphology()
    gram_reaction, cell_shape, cell_arrangement = run_gram_stain()
    run_biochemical_identification(gram_reaction, cell_shape, cell_arrangement)

    print(
        f"\nAnalysis complete for Patient: {patient_name} (ID: {patient_id})")
    if prelim_id:
        print(f"Preliminary colonial morphology identification: {prelim_id}")
    print("=" * 70)


if __name__ == "__main__":
    main()
