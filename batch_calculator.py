import streamlit as st

st.set_page_config(page_title="Batch Creation Calculator", page_icon="💊")

st.title("💊 Batch Creation Calculation Sheet")
st.subheader("Monocef 1 g (Ceftriaxone for Injection IP 1 g)")

st.markdown("---")

# Inputs
col1, col2 = st.columns(2)
with col1:
  potency_mcg_mg = st.number_input(
      "Potency in mcg/mg (As is basis)",
      min_value=0.1,
      value=832.0,
      step=0.1,
      format="%.1f",
  )
  strength_mg = st.number_input(
      "Strength in mg (Label Claim)", min_value=1.0, value=1000.0, step=10.0
  )

with col2:
  batch_size_kg = st.number_input(
      "Quantity Taken in Kg",
      min_value=0.001,
      value=149.962,
      step=0.001,
      format="%.3f",
  )
  range_percent = st.number_input(
      "Fill Weight Range (± %)",
      min_value=0.0,
      value=2.0,
      step=0.1,
      format="%.1f",
  )

# Calculations
fill_weight_mg = round((strength_mg * 1000) / potency_mcg_mg, 3)
exact_vials = (batch_size_kg * 1000 * 1000) / fill_weight_mg
theoretical_vials = round(exact_vials)

min_weight_mg = round(fill_weight_mg * (1 - (range_percent / 100)), 3)
max_weight_mg = round(fill_weight_mg * (1 + (range_percent / 100)), 3)

st.markdown("---")
st.subheader("Calculation Results")

res1, res2 = st.columns(2)
with res1:
  st.metric("Fill Weight per Vial", f"{fill_weight_mg:.3f} mg")
  st.metric("Min. Fill Weight", f"{min_weight_mg:.3f} mg")

with res2:
  st.metric("Theoretical Vials (Rounded)", f"{theoretical_vials:,} Vials")
  st.metric("Max. Fill Weight", f"{max_weight_mg:.3f} mg")

st.caption(f"Exact unrounded vials: {exact_vials:,.2f}")
