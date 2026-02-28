import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from openoa import PlantData, analysis, utils

st.set_page_config(page_title="OpenOA Wind Plant Explorer", layout="wide")

st.title("OpenOA Wind Plant Explorer (Minimal Demo)")
st.markdown("Basic interface to load data, clean it, fit power curve, and estimate AEP using NREL's OpenOA library.")

# Option A: Use built-in example data
if st.button("Load Example Data (La Haute Borne subset)"):
    # For real use: download/extract https://github.com/NREL/OpenOA/raw/main/examples/la_haute_borne.zip
    # Here we assume you placed a small .csv or use PlantData.from_ example if available
    # Placeholder – replace with actual loading logic
    try:
        # Example – adapt from OpenOA examples/notebooks
        plant = PlantData.from_plant_or_LaHauteBorne_subset(...)  # use real method
        st.session_state["plant"] = plant
        st.success("Example data loaded!")
    except Exception as e:
        st.error(f"Loading failed: {e}")

# Option B: File uploader (CSV/SCADA style)
uploaded_file = st.file_uploader("Upload your own SCADA CSV", type=["csv", "zip"])
if uploaded_file:
    # Parse logic here – very simplified
    df = pd.read_csv(uploaded_file)
    st.write("Preview:", df.head())
    # Then try to create PlantData(...) – needs specific columns: time, wtg_id, power, etc.
    # st.session_state["plant"] = PlantData(...)

if "plant" in st.session_state:
    plant = st.session_state["plant"]

    tab1, tab2, tab3 = st.tabs(["Data Overview", "Power Curve", "AEP Estimate"])

    with tab1:
        st.subheader("Raw vs QA Data")
        # Run basic QA
        plant.analysis.QA()
        st.write("Data after QA filters:", plant.data.head())

        fig, ax = plt.subplots()
        plant.data["power"].plot(ax=ax, label="Power")
        st.pyplot(fig)

    with tab2:
        st.subheader("Power Curve Fit")
        # Simple IEC power curve example
        pc = analysis.IECPowerCurve(plant)
        pc.run()
        fig = pc.plot()
        st.pyplot(fig)

    with tab3:
        st.subheader("Monte Carlo AEP")
        aep = analysis.MonteCarloAEP(plant)
        aep.run(n=500)  # small iterations for speed
        st.write(f"Estimated AEP: {aep.aep:.2f} MWh")
        st.write(f"Uncertainty: ±{aep.aep_uncertainty:.2f} MWh")

st.info("This is a proof-of-concept wrapper around OpenOA. Full features require proper SCADA formatting.")