
import streamlit as st
import joblib
import pandas as pd

# Load trained ML models only when required

@st.cache_resource
def load_diameter_model():
    return joblib.load("diameter_best_pipeline_compressed.pkl")

@st.cache_resource
def load_pha_model():
    return joblib.load("pha_best_pipeline.pkl")

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Planetary Defense Analytics",
    page_icon="☄️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0B1120;
    color: #E5E7EB;
}

/* Hide default Streamlit header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111C30;
    border-right: 1px solid #263750;
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

/* Sidebar text */
section[data-testid="stSidebar"] p {
    color: #AAB8CC;
}

/* Navigation buttons */
section[data-testid="stSidebar"] .stButton button {
    background: transparent;
    border: 1px solid transparent;
    color: #B8C5D8;
    text-align: left;
    justify-content: flex-start;
    border-radius: 9px;
    padding: 12px 15px;
    font-size: 15px;
    transition: 0.2s;
}

/* Hover */
section[data-testid="stSidebar"] .stButton button:hover {
    background-color: #20324C;
    border-color: #36516F;
    color: #FFFFFF;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Hero section */
.hero {
    background: linear-gradient(
        120deg,
        #172D49,
        #10243C,
        #123B50
    );
    border: 1px solid #31506B;
    border-radius: 18px;
    padding: 45px 40px;
    margin-bottom: 28px;
}

.hero-tag {
    color: #54D6C5;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 39px;
    line-height: 1.25;
    margin-top: 18px;
    margin-bottom: 15px;
}

.hero p {
    color: #C2D0E0;
    font-size: 16px;
    line-height: 1.8;
    max-width: 720px;
}

.hero-bottom {
    color: #54D6C5;
    font-size: 13px;
    margin-top: 25px;
    letter-spacing: 1px;
}

/* Information cards */
.info-card {
    background: #142238;
    border: 1px solid #2B405B;
    border-radius: 14px;
    padding: 24px;
    min-height: 180px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #FFFFFF;
    font-size: 19px;
}

.info-card p {
    color: #AABBD0;
    font-size: 14px;
    line-height: 1.7;
}

.card-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

/* Section headings */
.section-heading {
    color: #FFFFFF;
    font-size: 23px;
    font-weight: 650;
    margin-top: 30px;
    margin-bottom: 18px;
}

/* Sidebar brand */
.brand-title {
    color: #FFFFFF;
    font-size: 20px;
    font-weight: 750;
    letter-spacing: 0.5px;
}

.brand-subtitle {
    color: #54D6C5;
    font-size: 14px;
    letter-spacing: 2px;
}

.sidebar-footer {
    color: #71839C;
    font-size: 11px;
    border-top: 1px solid #263750;
    padding-top: 18px;
    margin-top: 35px;
}


/* Diameter prediction parameter box */

.parameter-box {
    background: #142238;
    border: 1px solid #36516F;
    border-radius: 16px;
    padding: 28px;
    margin-top: 15px;
    margin-bottom: 25px;
}

.parameter-box h3 {
    color: #FFFFFF !important;
    font-size: 21px;
    margin-bottom: 22px;
}

/* Input labels */

/* Asteroid parameter labels - high visibility */

div[data-testid="stNumberInput"] label p {
    color: #FFFFFF !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

/* Input values */
div[data-testid="stNumberInput"] input {
    color: #FFFFFF !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    background-color: #1D2D45 !important;
}


/* Prediction result box */

.result-box {
    background: linear-gradient(120deg, #123B50, #172D49);
    border: 1px solid #54D6C5;
    border-radius: 16px;
    padding: 28px;
    margin-top: 25px;
}

.result-box h3 {
    color: #54D6C5 !important;
    font-size: 20px;
}

.result-value {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 750;
    margin-top: 12px;
}


/* Predict Diameter Button */

div[data-testid="stFormSubmitButton"] button {
    background-color: #00BFA6 !important;
    color: #071A2B !important;
    font-size: 35px !important;
    font-weight: 800 !important;
    padding: 14px 25px !important;
    border: 1px solid #00E5C3 !important;
    border-radius: 10px !important;
    min-height: 55px !important;
}

div[data-testid="stFormSubmitButton"] button p {
    font-size: 22px !important;
    font-weight: 800 !important;
    color: #071A2B !important;
}

/* Button Hover Effect */

div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #00E5C3 !important;
    color: #071A2B !important;
    border-color: #FFFFFF !important;
}


</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR BRAND
# ----------------------------------

st.sidebar.markdown("""
<div style="font-size:36px;">☄️</div>

<div class="brand-title">
    PLANETARY DEFENSE
</div>

<div class="brand-subtitle">
    ANALYTICS PLATFORM
</div>
""", unsafe_allow_html=True)


st.sidebar.markdown(
    "<p style='font-size:11px; letter-spacing:2px;'>MAIN MENU</p>",
    unsafe_allow_html=True
)


# ----------------------------------
# NAVIGATION
# ----------------------------------

if "page" not in st.session_state:
    st.session_state.page = "Home"


def set_page(page_name):
    st.session_state.page = page_name


pages = [
    ("⌂    Home", "Home"),
    ("◈    PHA Classification", "PHA Classification"),
    ("☄️   Diameter Prediction", "Diameter Prediction")
]

for label, page_name in pages:

    if st.session_state.page == page_name:
        st.sidebar.markdown(
            """
            <div style="
                background:#203B55;
                border-left:4px solid #54D6C5;
                border-radius:8px;
                padding:11px 13px;
                color:white;
                font-size:14px;
                margin-bottom:7px;">
            """ + label + """
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.sidebar.button(
            label,
            key="nav_" + page_name,
            use_container_width=True,
            on_click=set_page,
            args=(page_name,)
        )


st.sidebar.markdown("""
<div class="sidebar-footer">
    MACHINE LEARNING PROJECT<br><br>
    Planetary Defense Analytics<br>
    Project Version 2.0
</div>
""", unsafe_allow_html=True)


# ==================================
# HOME PAGE
# ==================================



if st.session_state.page == "Home":

    st.markdown("""
    <h1 style="margin-bottom:0px; padding-bottom:0px;">
        ☄️ PLANETARY DEFENSE ANALYTICS
    </h1>
    <h3 style="text-align:center;">
        Explore. Predict. Protect Earth.
    </h3>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <p style="margin-top:5px; margin-bottom:5px; line-height:1.5;">
    An AI-powered platform to analyze asteroid properties,
    estimate their diameter and identify Potentially Hazardous
    Asteroids using Machine Learning.
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    # PROJECT OVERVIEW
    st.header("Project Overview")

    col1, col2 = st.columns(2)

    with col2:
        with st.container(border=True):
            st.subheader("📏 Diameter Prediction")

            st.write(
                "Estimate asteroid diameter in kilometres "
                "using physical and orbital characteristics "
                "through Machine Learning Regression."
            )


    with col1:
        with st.container(border=True):
            st.subheader("🛡️ PHA Classification")

            st.write(
                "Identify whether an asteroid is Potentially "
                "Hazardous or Non-Potentially Hazardous "
                "using Machine Learning Classification."
            )


    st.divider()

    # HOW IT WORKS
    st.header("⚙️ How It Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        with st.container(border=True):
            st.subheader("01")
            st.markdown("**Input Data**")
            st.write("Enter asteroid physical and orbital parameters.")

    with step2:
        with st.container(border=True):
            st.subheader("02")
            st.markdown("**ML Processing**")
            st.write("Trained Machine Learning pipelines analyze the data.")

    with step3:
        with st.container(border=True):
            st.subheader("03")
            st.markdown("**Prediction**")
            st.write("View diameter estimation or PHA classification.")

    st.divider()

    # ABOUT
    st.header("🌌 About This Project")

    st.write(
        "This project focuses on analyzing Near-Earth Objects (NEOs) "
        "using scientific data and Machine Learning techniques. "
        "It explores asteroid physical and orbital properties "
        "to develop predictive models for diameter estimation "
        "and potentially hazardous asteroid classification."
    )

    st.info("Turning Space Data into Intelligent Insights.")

    st.divider()

    # TECHNOLOGIES
    st.header("💻 Technologies Used")

    tech1, tech2, tech3, tech4, tech5 = st.columns(
        [1, 1, 1, 1, 1],
        gap="small"
    )

    with tech1:
        st.markdown("🐍 **Python**")

    with tech2:
        st.markdown("📊 **Pandas**")

    with tech3:
        st.markdown("🤖 **Scikit-learn**")

    with tech4:
        st.markdown("🧠 **Machine Learning**")

    with tech5:
        st.markdown("🌐 **Streamlit**")
    st.divider()

    st.caption(
        "PLANETARY DEFENSE ANALYTICS | MP2 MACHINE LEARNING PROJECT"
    )


# ==================================
# DIAMETER PREDICTION PAGE
# ==================================



elif st.session_state.page == "Diameter Prediction":

    st.title("☄️ Asteroid Diameter Prediction")

    st.write(
        "Enter the physical and orbital characteristics "
        "of an asteroid to estimate its diameter."
    )

    with st.form("diameter_prediction_form"):


        st.subheader("Asteroid Parameters")

        col1, col2, col3 = st.columns(3)

        with col1:
            H = st.number_input("Absolute Magnitude (H)", value=0.0)
            albedo = st.number_input("Albedo", value=0.0)
            e = st.number_input("Eccentricity (e)", value=0.0)
            a = st.number_input("Semi-major Axis (a)", value=0.0)

        with col2:
            q = st.number_input("Perihelion Distance (q)", value=0.0)
            i = st.number_input("Inclination (i)", value=0.0)
            om = st.number_input("Longitude of Ascending Node (om)", value=0.0)
            w = st.number_input("Argument of Perihelion (w)", value=0.0)

        with col3:
            ma = st.number_input("Mean Anomaly (ma)", value=0.0)
            n = st.number_input("Mean Motion (n)", value=0.0)
            tp = st.number_input("Time of Perihelion (tp)", value=0.0)

        predict_button = st.form_submit_button(
            "Predict Diameter",
            use_container_width=True
        )

    if predict_button:

        if albedo <= 0 or a <= 0 or q <= 0 or n <= 0 or tp <= 0:

            st.warning("Please enter valid positive values for Albedo, a, q, n and tp.")

        else:

            input_data = pd.DataFrame([{
                "H": H,
                "albedo": albedo,
                "e": e,
                "a": a,
                "q": q,
                "i": i,
                "om": om,
                "w": w,
                "ma": ma,
                "n": n,
                "tp": tp
            }])

            try:
             
                diameter_model = load_diameter_model()
                prediction = diameter_model.predict(input_data)[0]

                with st.container(border=True):

                    st.markdown(
                        "<h3 style='text-align:center; color:#54D6C5;'>Prediction</h3>",
                        unsafe_allow_html=True
                    )

                    st.markdown("")

                    st.markdown(
                        "<p style='text-align:center; color:#C2D0E0;'>Estimated Asteroid Diameter</p>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"<h1 style='text-align:center; color:#FFFFFF; font-size:42px;'>{prediction:.4f} km</h1>",
                        unsafe_allow_html=True
                    )

            


            except Exception as error:
                st.error(f"Prediction Error: {error}")



# ==================================
# PHA CLASSIFICATION PAGE
# ==================================



elif st.session_state.page == "PHA Classification":

    st.title("🛡️ PHA Classification")

    st.write(
        "Enter the physical and orbital characteristics "
        "of an asteroid to identify whether it is a "
        "Potentially Hazardous Asteroid."
    )

    with st.form("pha_prediction_form"):

        st.subheader("Asteroid Parameters")

        col1, col2, col3 = st.columns(3)

        with col1:
            H = st.number_input("Absolute Magnitude (H)", value=0.0)
            e = st.number_input("Eccentricity (e)", value=0.0)
            a = st.number_input("Semi-major Axis (a)", value=0.0)

        with col2:
            i = st.number_input("Inclination (i)", value=0.0)
            om = st.number_input("Longitude of Ascending Node (om)", value=0.0)
            w = st.number_input("Argument of Perihelion (w)", value=0.0)

        with col3:
            ma = st.number_input("Mean Anomaly (ma)", value=0.0)
            n = st.number_input("Mean Motion (n)", value=0.0)
            tp = st.number_input("Time of Perihelion (tp)", value=0.0)

        predict_button = st.form_submit_button(
            "Predict PHA Classification",
            use_container_width=True
        )

    if predict_button:

        if a <= 0 or n <= 0 or tp <= 0:

            st.warning("Please enter valid positive values.")

        else:

            input_data = pd.DataFrame([{
                "H": H,
                "e": e,
                "a": a,
                "i": i,
                "om": om,
                "w": w,
                "ma": ma,
                "n": n,
                "tp": tp
            }])

            try:
                pha_model = load_pha_model()
                prediction = pha_model.predict(input_data)[0]

                # Complete result inside one container
                with st.container(border=True):

                    st.markdown(
                        "<h3 style='color:#54D6C5;'>Prediction Result</h3>",
                        unsafe_allow_html=True
                    )

                    if prediction == "Y":
                        st.markdown(
                            "<h2 style='color:#FFD166;'>"
                            "⚠️ Potentially Hazardous Asteroid"
                            "</h2>",
                            unsafe_allow_html=True
                        )
                        st.write("Classification: PHA (Y)")

                    else:
                        st.markdown(
                            "<h2 style='color:#54D6C5;'>"
                            "✅ Non-Potentially Hazardous Asteroid"
                            "</h2>",
                            unsafe_allow_html=True
                        )
                        st.write("Classification: Non-PHA (N)")

            except Exception as error:
                st.error(f"Prediction Error: {error}")
