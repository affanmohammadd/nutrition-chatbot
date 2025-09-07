import streamlit as st
import pandas as pd
from fuzzywuzzy import process

# Load Excel file
df = pd.read_excel("nutrition_updated.xlsx")
df["Food"] = df["Food"].str.lower()

# App Title
st.title("🥗 Nutrition Info Chatbot (with Smart Fuzzy Match)")
st.write("Enter any food or drink name (with or without exact spelling)")

# Input
user_input = st.text_input("Enter food name:").strip().lower()

# Fuzzy match logic
def get_best_match(query, choices):
    best_match, score = process.extractOne(query, choices)
    return best_match if score >= 60 else None

# Search and display result
if user_input:
    matched = get_best_match(user_input, df["Food"].tolist())
    if matched:
        row = df[df["Food"] == matched].iloc[0]
        st.markdown(f"### 🍽️ {row['Food'].title()} Nutrition Facts")
        for col in df.columns:
            if col != "Food":
                unit = "µg" if "µg" in col or "Âµg" in col else ""
                st.markdown(f"- **{col}**: {row[col]} {unit}")
    else:
        st.error("❌ No good match found. Try another word.")