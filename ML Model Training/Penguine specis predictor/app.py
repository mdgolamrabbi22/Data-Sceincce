import joblib
import streamlit as st
import numpy as np

# ---------- Page setup ----------
st.set_page_config(
    page_title="Penguin Species Predictor",
    page_icon="🐧",
    layout="centered",
)

# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(160deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
    }
    .block-container { padding-top: 2rem; max-width: 780px; }

    .hero {
        text-align: center;
        padding: 1.6rem 1rem;
        border-radius: 22px;
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(8px);
        margin-bottom: 1.4rem;
    }
    .hero h1 { color: #ffffff; font-size: 2.3rem; margin: 0; }
    .hero p  { color: #bfe3f0; margin: 0.4rem 0 0 0; font-size: 1.05rem; }

    .section-title {
        color: #8fd3f4;
        font-weight: 700;
        font-size: 1.1rem;
        margin: 0.6rem 0 0.2rem 0;
    }
    label, .stSelectbox label, .stNumberInput label { color: #e8f6fb !important; }

    div.stButton > button {
        width: 100%;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: white;
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(0, 114, 255, 0.45);
        color: white;
    }

    .result-card {
        text-align: center;
        padding: 1.8rem 1rem;
        border-radius: 22px;
        margin-top: 1.4rem;
        background: rgba(255, 255, 255, 0.10);
        border: 1px solid rgba(255, 255, 255, 0.25);
    }
    .result-emoji { font-size: 4rem; }
    .result-name  { color: #ffffff; font-size: 2.2rem; font-weight: 800; margin: 0.2rem 0; }
    .result-conf  { color: #7dffb3; font-size: 1.3rem; font-weight: 700; }
    .result-fact  { color: #cfe9f3; margin-top: 0.6rem; font-size: 1rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Load model ----------
model = joblib.load("Penguine_Species_predict.pkl")

island_map = {"Biscoe": 0, "Dream": 1, "Torgersen": 2}

species_info = {
    "Adelie": ("🐧", "Adelie penguins are small and bold, found all around Antarctica."),
    "Chinstrap": ("🧊", "Chinstrap penguins are named for the thin black band under their head."),
    "Gentoo": ("👑", "Gentoo penguins are the fastest swimmers, with a bright orange beak."),
}

# ---------- Header ----------
st.markdown(
    """
    <div class="hero">
        <h1>🐧 Penguin Species Predictor</h1>
        <p>Enter the measurements below and let the AI identify the species.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Inputs ----------
st.markdown('<div class="section-title">📍 Location</div>',
            unsafe_allow_html=True)
island_name = st.selectbox("Select the Island", list(island_map.keys()))
island = island_map[island_name]

st.markdown('<div class="section-title">📏 Measurements</div>',
            unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    bill_length = st.number_input(
        "Bill Length (mm)", min_value=32.0, max_value=60.0, value=44.0, step=0.1
    )
    flipper_length = st.number_input(
        "Flipper Length (mm)", min_value=172.0, max_value=231.0, value=200.0, step=1.0
    )

with col2:
    bill_depth = st.number_input(
        "Bill Depth (mm)", min_value=13.0, max_value=21.0, value=17.0, step=0.1
    )
    body_mass = st.number_input(
        "Body Mass (g)", min_value=2700.0, max_value=6300.0, value=4200.0, step=50.0
    )

st.write("")

# ---------- Prediction ----------
if st.button("🔍 Predict Penguin Species"):
    input_data = np.array(
        [[island, bill_length, bill_depth, flipper_length, body_mass]]
    )

    prediction = model.predict(input_data)
    prob = model.predict_proba(input_data)[0]

    species = str(prediction[0])
    confidence = prob.max() * 100
    emoji, fact = species_info.get(
        species, ("🐧", "A fascinating penguin species!"))

    st.balloons()

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-emoji">{emoji}</div>
            <div class="result-name">{species}</div>
            <div class="result-conf">Confidence: {confidence:.2f}%</div>
            <div class="result-fact">{fact}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.progress(float(prob.max()))

# ---------- Footer ----------
st.markdown(
    "<p style='text-align:center; color:#8fb8c9; margin-top:2rem;'>"
    "Made with ❤️ using Streamlit & Machine Learning</p>",
    unsafe_allow_html=True,
)
