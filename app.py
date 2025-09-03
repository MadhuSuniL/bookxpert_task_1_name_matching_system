import streamlit as st
from rapidfuzz import process
import pandas as pd
import time

st.set_page_config(
    page_title="Name Matching System",
    page_icon="🔍",
    layout="centered"
)

st.markdown("""
    <style>
        .main {
            background: linear-gradient(to right, #f9f9f9, #ffe6f0);
        }
        .stTextInput input {
            border: 2px solid #ff4b8b;
            border-radius: 10px;
            padding: 10px;
        }
        .footer {
            text-align: center;
            color: gray;
            margin-top: 50px;
            font-size: 14px;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_names(file_path):
    with open(file_path) as file:
        return [name.lower().strip() for name in file.readlines()]

names = load_names("src/data/Names.txt")

st.title("✨Name Matching System")
st.caption("Type a name and discover the closest matches with similarity scores.")

query = st.text_input("Enter a name:")

if query:
    with st.spinner("Finding the best matches..."):
        matches = process.extract(query.lower(), names, limit=100)

    best = matches[0]
    
    st.subheader("Best Match")
    placeholder = st.empty()
    text = f"{best[0].title()} (Score: {best[1]})"
    for i in range(len(text) + 1):
        placeholder.markdown(f"**{text[:i]}**")
        time.sleep(0.02)

    st.subheader("Other Top 100 Matches")
    df = pd.DataFrame(matches[1:], columns=["Name", "Score", "_"])
    df['Name'] = df['Name'].apply(lambda x : x.title())
    st.dataframe(df[["Name", "Score"]], use_container_width=True, height=400)

st.markdown(
    "<div class='footer'>Name Matching System — Built with Streamlit & RapidFuzz</div>",
    unsafe_allow_html=True
)
