def prompt_option(prompt, allowed_values):
    normalized = {key.lower(): value for key, value in allowed_values.items()}
    while True:
        response = input(prompt).strip().lower()
        if response in normalized:
            return normalized[response]
        print("Invalid entry. Please choose from:",
              ", ".join(sorted(set(normalized.values()))))


def run_colonial_morphology():
    print("\n--- PHASE 1: COLONIAL MORPHOLOGY OF PATHOGEN ON AGAR PLATE ---")
    print("\nEnter colony morphology values using the allowed options below:")
    print(" - Size: Small, Medium, Large")
    print(" - Color: White, Brown, Red")
    print(" - Shape: Round, Irregular")
    print(" - Elevation: Flat, Raised, Convex")
    print(" - Margin: Entire, Undulate")
    print(" - Texture: Smooth, Rough")
    print(" - Opacity: Opaque, Translucent")
    print(" - Consistency: Butyrous, Viscous")
    print(" - Odor: Fruity, Pungent")
    print(" - Hemolysis: Alpha, Beta, Gamma")
    print(" - Pigmentation: Non-pigmented, Pigmented")
    print(" - Surface: Smooth, Rough")

    colony_size = prompt_option("Enter Colony Size (Small/Medium/Large): ", {
        "small": "Small",
        "medium": "Medium",
        "large": "Large",
    })
    colony_color = prompt_option("Enter Colony Color (White/Brown/Red): ", {
        "white": "White",
        "brown": "Brown",
        "red": "Red",
    })
    colony_shape = prompt_option("Enter Colony Shape (Round/Irregular): ", {
        "round": "Round",
        "irregular": "Irregular",
    })
    colony_elevation = prompt_option("Enter Colony Elevation (Flat/Raised/Convex): ", {
        "flat": "Flat",
        "raised": "Raised",
        "convex": "Convex",
    })
    colony_margin = prompt_option("Enter Colony Margin (Entire/Undulate): ", {
        "entire": "Entire",
        "undulate": "Undulate",
    })
    colony_texture = prompt_option("Enter Colony Texture (Smooth/Rough): ", {
        "smooth": "Smooth",
        "rough": "Rough",
    })
    colony_opacity = prompt_option("Enter Colony Opacity (Opaque/Translucent): ", {
        "opaque": "Opaque",
        "translucent": "Translucent",
    })
    colony_consistency = prompt_option("Enter Colony Consistency (Butyrous/Viscous): ", {
        "butyrous": "Butyrous",
        "viscous": "Viscous",
    })
    colony_odor = prompt_option("Enter Colony Odor (Fruity/Pungent): ", {
        "fruity": "Fruity",
        "pungent": "Pungent",
    })
    colony_hemolysis = prompt_option("Enter Colony Hemolysis (Alpha/Beta/Gamma): ", {
        "alpha": "Alpha",
        "beta": "Beta",
        "gamma": "Gamma",
    })
    colony_pigmentation = prompt_option("Enter Colony Pigmentation (Non-pigmented/Pigmented): ", {
        "non-pigmented": "Non-pigmented",
        "pigmented": "Pigmented",
    })
    colony_surface = prompt_option("Enter Colony Surface (Smooth/Rough): ", {
        "smooth": "Smooth",
        "rough": "Rough",
    })

    feature_values = {
        "Size": colony_size,
        "Color": colony_color,
        "Shape": colony_shape,
        "Elevation": colony_elevation,
        "Margin": colony_margin,
        "Texture": colony_texture,
        "Opacity": colony_opacity,
        "Consistency": colony_consistency,
        "Odor": colony_odor,
        "Hemolysis": colony_hemolysis,
        "Pigmentation": colony_pigmentation,
        "Surface": colony_surface,
    }

    candidate_profiles = {
        "Staphylococcus aureus": {
            "Size": {"Medium", "Large"},
            "Color": {"White"},
            "Shape": {"Round"},
            "Elevation": {"Raised", "Convex"},
            "Margin": {"Entire"},
            "Texture": {"Smooth"},
            "Opacity": {"Opaque"},
            "Consistency": {"Butyrous"},
            "Odor": {"Pungent"},
            "Hemolysis": {"Beta"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Smooth"},
        },
        "Streptococcus spp.": {
            "Size": {"Small", "Medium"},
            "Color": {"White", "Brown"},
            "Shape": {"Round"},
            "Elevation": {"Raised", "Convex"},
            "Margin": {"Entire"},
            "Texture": {"Smooth"},
            "Opacity": {"Translucent"},
            "Consistency": {"Butyrous"},
            "Hemolysis": {"Alpha", "Beta"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Smooth"},
        },
        "Escherichia coli": {
            "Size": {"Medium", "Large"},
            "Color": {"White"},
            "Shape": {"Round"},
            "Elevation": {"Flat", "Raised"},
            "Margin": {"Entire"},
            "Texture": {"Smooth"},
            "Opacity": {"Opaque", "Translucent"},
            "Consistency": {"Butyrous", "Viscous"},
            "Odor": {"Pungent"},
            "Hemolysis": {"Beta", "Gamma"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Smooth"},
        },
        "Pseudomonas aeruginosa": {
            "Size": {"Medium"},
            "Color": {"White", "Brown"},
            "Shape": {"Irregular"},
            "Elevation": {"Flat", "Raised"},
            "Margin": {"Undulate"},
            "Texture": {"Rough"},
            "Opacity": {"Translucent"},
            "Consistency": {"Viscous"},
            "Odor": {"Fruity", "Pungent"},
            "Hemolysis": {"Alpha", "Gamma"},
            "Pigmentation": {"Pigmented", "Non-pigmented"},
            "Surface": {"Rough"},
        },
        "Klebsiella pneumoniae": {
            "Size": {"Medium", "Large"},
            "Color": {"White"},
            "Shape": {"Round"},
            "Elevation": {"Convex", "Raised"},
            "Margin": {"Entire"},
            "Texture": {"Smooth"},
            "Opacity": {"Opaque"},
            "Consistency": {"Viscous"},
            "Hemolysis": {"Gamma"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Smooth"},
        },
        "Serratia marcescens": {
            "Size": {"Small", "Medium"},
            "Color": {"Red"},
            "Shape": {"Round"},
            "Elevation": {"Convex"},
            "Margin": {"Entire"},
            "Texture": {"Smooth"},
            "Opacity": {"Opaque"},
            "Consistency": {"Butyrous"},
            "Hemolysis": {"Gamma"},
            "Pigmentation": {"Pigmented"},
            "Surface": {"Smooth"},
        },
        "Proteus spp.": {
            "Size": {"Small", "Medium"},
            "Color": {"White", "Brown"},
            "Shape": {"Irregular"},
            "Margin": {"Undulate"},
            "Texture": {"Rough"},
            "Opacity": {"Translucent"},
            "Consistency": {"Viscous"},
            "Odor": {"Pungent"},
            "Hemolysis": {"Gamma"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Rough"},
        },
        "Salmonella spp.": {
            "Size": {"Medium", "Large"},
            "Color": {"White", "Brown"},
            "Shape": {"Irregular"},
            "Margin": {"Undulate"},
            "Texture": {"Rough"},
            "Opacity": {"Translucent"},
            "Consistency": {"Viscous"},
            "Odor": {"Pungent"},
            "Hemolysis": {"Gamma"},
            "Pigmentation": {"Non-pigmented"},
            "Surface": {"Rough"},
        },
    }

    feature_weights = {
        "Color": 3,
        "Hemolysis": 3,
        "Consistency": 2,
        "Texture": 2,
        "Odor": 2,
        "Shape": 1,
        "Size": 1,
        "Elevation": 1,
        "Margin": 1,
        "Opacity": 1,
        "Pigmentation": 1,
        "Surface": 1,
    }

    scores = []
    for species, profile in candidate_profiles.items():
        match_score = 0
        max_score = 0
        for feature, expected_values in profile.items():
            weight = feature_weights.get(feature, 1)
            max_score += weight
            if feature_values.get(feature) in expected_values:
                match_score += weight
        if max_score:
            scores.append((match_score / max_score, species))

    scores.sort(reverse=True, key=lambda item: item[0])

    identification = None
    if scores:
        best_score, best_species = scores[0]
        if best_score >= 0.75:
            identification = f"Likely {best_species} ({best_score * 100:.0f}% match)"
        elif best_score >= 0.50:
            second_score = scores[1][0] if len(scores) > 1 else 0
            if second_score >= best_score - 0.10:
                other_species = scores[1][1]
                identification = (
                    f"Possible {best_species} ({best_score * 100:.0f}% match); differential includes {other_species}."
                )
            else:
                identification = f"Possible {best_species} ({best_score * 100:.0f}% match)"

    print("\n--- Preliminary Report ---")
    if identification:
        print("Preliminary Identification:", identification)
    else:
        print(
            "Preliminary Identification: Unidentified Pathogen - Further Testing Required.")
        print("Note: Colonial morphology is highly subjective. This suggestion is based on the most obvious features and is not a definitive identification.")

    return identification


if __name__ == "__main__":
    run_colonial_morphology()
