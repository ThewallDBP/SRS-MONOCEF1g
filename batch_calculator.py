def calculate_batch(potency_mcg_mg, batch_size_kg, strength_mg=1000, range_percent=2.0):
    # 1. Fill weight per vial in mg (rounded to 3 decimal places)
    fill_weight_mg = round((strength_mg * 1000) / potency_mcg_mg, 3)

    # 2. Theoretical vials required (rounded to nearest natural number)
    exact_vials = (batch_size_kg * 1000 * 1000) / fill_weight_mg
    theoretical_vials = round(exact_vials)

    # 3. Minimum and Maximum fill weight in mg (rounded to 3 decimal places)
    min_weight_mg = round(fill_weight_mg * (1 - (range_percent / 100)), 3)
    max_weight_mg = round(fill_weight_mg * (1 + (range_percent / 100)), 3)

    return {
        "Potency (mcg/mg)": potency_mcg_mg,
        "Batch Size (Kg)": batch_size_kg,
        "Fill Weight per Vial (mg)": f"{fill_weight_mg:.3f}",
        "Theoretical Vials": theoretical_vials,
        "Min Fill Weight (mg)": f"{min_weight_mg:.3f}",
        "Max Fill Weight (mg)": f"{max_weight_mg:.3f}",
    }


# Example using your sheet's values:
result = calculate_batch(potency_mcg_mg=832.0, batch_size_kg=149.962)
for key, value in result.items():
  print(f"{key}: {value}")
