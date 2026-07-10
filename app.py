"""
app.py
------
AgroAssist - an offline AI agricultural assistant powered by Gemma 4 E2B
(running locally via Ollama) for Nigerian smallholder farmers.

Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd

from ollama_client import ask_gemma, check_connection
import prompts
import census

st.set_page_config(page_title="AgroAssist", page_icon="🌾", layout="wide")

# ---------- Sidebar navigation ----------
st.sidebar.title("🌾 AgroAssist")
st.sidebar.caption("Offline AI Farming Assistant — powered by Gemma 4 E2B")

PAGES = [
    "🏠 Home",
    "🌱 Crop Knowledge",
    "🐄 Animal Farming",
    "🩺 Disease Diagnosis",
    "📅 Step-by-Step Guide",
    "🏭 Value Addition",
    "📊 Farm Census",
    "🧭 Farm Planner",
]
page = st.sidebar.radio("Navigate", PAGES)

with st.sidebar:
    st.divider()
    if st.button("Check Gemma connection"):
        with st.spinner("Pinging local Gemma 4 E2B model..."):
            ok = check_connection()
        if ok:
            st.success("Connected to Gemma 4 E2B via Ollama ✅")
        else:
            st.error("Could not reach Ollama. Run `ollama serve` and make sure the model is pulled.")

# ---------- HOME ----------
if page == "🏠 Home":
    st.title("🌾 AgroAssist")
    st.subheader("Your AI farming companion, from first seed to final sale")
    st.markdown(
        """
        Many farmers, especially beginners, struggle because reliable agricultural
        knowledge is scattered, expensive, or hard to access. **AgroAssist** puts a
        knowledgeable farming assistant in your pocket — running fully **offline**
        on Gemma 4 E2B, so it works even without a stable internet connection.

        **What you can do here:**
        - 🌱 **Crop Knowledge** — full cultivation guides for food crops, cash crops, horticulture, and forestry
        - 🐄 **Animal Farming** — rearing guides for livestock, poultry, fishery, apiculture, heliculture, sericulture
        - 🩺 **Disease Diagnosis** — describe symptoms, get possible causes, treatment, and prevention
        - 📅 **Step-by-Step Guide** — a week-by-week plan from planting to harvest
        - 📊 **Farm Census** — replace the paper notebook with digital record-keeping
        - 🧭 **Farm Planner** — a customized plan based on your farm size, budget, and region

        *Built for the "Build with Gemma" Hackathon — Agriculture & Food Security track.*
        """
    )

# ---------- CROP KNOWLEDGE ----------
elif page == "🌱 Crop Knowledge":
    st.title("🌱 Crop Knowledge")
    category = st.selectbox("Choose a category", list(prompts.CROP_OPTIONS.keys()))
    crop = st.selectbox("Choose a crop", prompts.CROP_OPTIONS[category])
    custom_crop = st.text_input("Or type a different crop not listed above (optional)")
    final_crop = custom_crop.strip() if custom_crop.strip() else crop

    if st.button("Get Cultivation Guide", type="primary"):
        system, user = prompts.crop_knowledge_prompt(category, final_crop)
        st.subheader(f"Cultivation Guide: {final_crop}")
        placeholder = st.empty()
        with st.spinner("Gemma is preparing your guide..."):
            ask_gemma(system, user, stream_to=placeholder)

# ---------- ANIMAL FARMING ----------
elif page == "🐄 Animal Farming":
    st.title("🐄 Animal Farming")
    category = st.selectbox("Choose a category", list(prompts.ANIMAL_OPTIONS.keys()))
    animal = st.selectbox("Choose an animal/species", prompts.ANIMAL_OPTIONS[category])
    custom_animal = st.text_input("Or type a different animal not listed above (optional)")
    final_animal = custom_animal.strip() if custom_animal.strip() else animal

    if st.button("Get Rearing Guide", type="primary"):
        system, user = prompts.animal_farming_prompt(category, final_animal)
        st.subheader(f"Rearing Guide: {final_animal}")
        placeholder = st.empty()
        with st.spinner("Gemma is preparing your guide..."):
            ask_gemma(system, user, stream_to=placeholder)

# ---------- DISEASE DIAGNOSIS ----------
elif page == "🩺 Disease Diagnosis":
    st.title("🩺 Disease Diagnosis")
    st.caption("Describe what you're seeing, in your own words — no need for perfect grammar.")
    subject_type = st.radio("What are you describing?", ["Crop", "Livestock/Animal"], horizontal=True)
    description = st.text_area(
        "Describe the symptoms",
        placeholder='e.g. "My cassava leaves are turning yellow and curling at the edges."',
        height=100,
    )

    if st.button("Diagnose", type="primary"):
        if not description.strip():
            st.warning("Please describe the symptoms first.")
        else:
            system, user = prompts.disease_diagnosis_prompt(description, subject_type)
            st.subheader("Diagnosis & Recommendations")
            placeholder = st.empty()
            with st.spinner("Gemma is analyzing the symptoms..."):
                ask_gemma(system, user, stream_to=placeholder)
            st.info(
                "⚠️ This is preliminary AI guidance, not a certified diagnosis. "
                "For valuable crops/animals or uncertain cases, please contact a "
                "local agricultural extension officer."
            )

# ---------- STEP-BY-STEP GUIDE ----------
elif page == "📅 Step-by-Step Guide":
    st.title("📅 Step-by-Step Farming Guide")
    subject = st.text_input("What do you want to grow or raise?", placeholder="e.g. Tomatoes, Broiler chicken, Catfish")
    duration = st.slider("Estimated duration in weeks (Gemma will correct this if unrealistic)", 2, 52, 12)

    if st.button("Generate Guide", type="primary"):
        if not subject.strip():
            st.warning("Please tell me what you want to grow or raise.")
        else:
            system, user = prompts.stepwise_guide_prompt(subject, duration)
            st.subheader(f"Week-by-Week Guide: {subject}")
            placeholder = st.empty()
            with st.spinner("Gemma is building your timeline..."):
                ask_gemma(system, user, stream_to=placeholder)

# ---------- VALUE ADDITION ----------
elif page == "🏭 Value Addition":
    st.title("🏭 Value Addition / Processing Guide")
    st.caption("Turn your raw harvest, timber, or animal skin into a finished product you can sell for more.")

    category = st.selectbox("Choose a raw material category", list(prompts.PROCESSING_OPTIONS.keys()))
    material = st.selectbox("Choose the specific material", prompts.PROCESSING_OPTIONS[category])
    custom_material = st.text_input("Or type a different material not listed above (optional)")
    final_material = custom_material.strip() if custom_material.strip() else material

    if st.button("Get Processing Guide", type="primary"):
        system, user = prompts.processing_guide_prompt(category, final_material)
        st.subheader(f"Processing Guide: {final_material} → Finished Product")
        placeholder = st.empty()
        with st.spinner("Gemma is preparing your processing guide..."):
            ask_gemma(system, user, stream_to=placeholder)

# ---------- FARM CENSUS ----------
elif page == "📊 Farm Census":
    st.title("📊 Farm Census — Record Keeping")
    tab1, tab2 = st.tabs(["🌱 Crop Records", "🐄 Livestock Records"])

    with tab1:
        st.subheader("Add a crop record")
        with st.form("crop_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            crop_name = c1.text_input("Crop name")
            planted = c2.number_input("Number planted", min_value=0, step=1)
            germinated = c3.number_input("Number germinated", min_value=0, step=1)
            c4, c5, c6 = st.columns(3)
            diseased = c4.number_input("Number diseased", min_value=0, step=1)
            dead = c5.number_input("Number dead", min_value=0, step=1)
            harvested = c6.number_input("Number harvested", min_value=0, step=1)
            sold = st.number_input("Number sold", min_value=0, step=1)
            submitted = st.form_submit_button("Save Record")
            if submitted:
                if crop_name.strip():
                    census.add_crop_record(crop_name, planted, germinated, diseased, dead, harvested, sold)
                    st.success(f"Record saved for {crop_name}!")
                else:
                    st.warning("Please enter a crop name.")

        st.subheader("Your Crop Records")
        crop_df = census.load_crop_records()
        st.dataframe(crop_df, use_container_width=True)

        if not crop_df.empty:
            st.subheader("Summary by Crop")
            summary = census.crop_summary(crop_df)
            st.dataframe(summary, use_container_width=True)
            st.bar_chart(summary.set_index("crop")[["number_planted", "number_harvested", "number_sold"]])

    with tab2:
        st.subheader("Add a livestock record")
        with st.form("livestock_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            animal_name = c1.text_input("Animal/species name")
            purchased = c2.number_input("Number purchased", min_value=0, step=1)
            births = c3.number_input("Births", min_value=0, step=1)
            c4, c5, c6 = st.columns(3)
            deaths = c4.number_input("Deaths", min_value=0, step=1)
            sick = c5.number_input("Sick animals", min_value=0, step=1)
            vaccinated = c6.number_input("Vaccinated animals", min_value=0, step=1)
            sold_l = st.number_input("Animals sold", min_value=0, step=1)
            submitted_l = st.form_submit_button("Save Record")
            if submitted_l:
                if animal_name.strip():
                    census.add_livestock_record(animal_name, purchased, births, deaths, sick, vaccinated, sold_l)
                    st.success(f"Record saved for {animal_name}!")
                else:
                    st.warning("Please enter an animal/species name.")

        st.subheader("Your Livestock Records")
        livestock_df = census.load_livestock_records()
        st.dataframe(livestock_df, use_container_width=True)

        if not livestock_df.empty:
            st.subheader("Summary by Animal")
            summary_l = census.livestock_summary(livestock_df)
            st.dataframe(summary_l, use_container_width=True)
            st.bar_chart(summary_l.set_index("animal")[["number_purchased", "births", "deaths", "animals_sold"]])

# ---------- FARM PLANNER ----------
elif page == "🧭 Farm Planner":
    st.title("🧭 Farm Planner")
    st.caption("Tell me your constraints, and Gemma will suggest a realistic starting plan.")

    col1, col2 = st.columns(2)
    farm_size = col1.text_input("Farm size (e.g. half a plot, 2 acres, 1 hectare)")
    budget = col2.text_input("Budget (e.g. ₦50,000, ₦200,000)")
    col3, col4 = st.columns(2)
    region = col3.text_input("State/Region (e.g. Imo State, Kano)")
    season = col4.selectbox("Season", ["Rainy season", "Dry season", "Not sure / year-round"])

    if st.button("Generate My Farm Plan", type="primary"):
        if not (farm_size.strip() and budget.strip() and region.strip()):
            st.warning("Please fill in farm size, budget, and region.")
        else:
            system, user = prompts.farm_planner_prompt(farm_size, budget, region, season)
            st.subheader("Your Customized Farm Plan")
            placeholder = st.empty()
            with st.spinner("Gemma is building your plan..."):
                ask_gemma(system, user, stream_to=placeholder)

# ---------- Footer ----------
st.sidebar.divider()
st.sidebar.caption("Runs 100% offline — no internet required after setup.")
