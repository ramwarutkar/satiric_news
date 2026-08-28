import streamlit as st
import requests

API_URL = "https://satiric-news.onrender.com"  # will change when we deploy

st.title("🗞️ Satirical News Generator")
st.write("Pulls real headlines and rewrites them as satire.")

col1, col2 = st.columns(2)
with col1:
    category = st.selectbox("Category", ["technology", "business", "sports", "science", "health", "entertainment"])
with col2:
    style = st.selectbox("Satire style", ["deadpan", "sarcastic", "punny"])

if st.button("Fetch Headlines"):
    response = requests.get(f"{API_URL}/headlines", params={"category": category, "page_size": 5})
    st.session_state["headlines"] = response.json()

if "headlines" in st.session_state:
    for i, article in enumerate(st.session_state["headlines"]):
        st.subheader(article["title"])
        st.caption(f"Source: {article['source']}")

        if st.button(f"Satirize this", key=f"satirize_{i}"):
            with st.spinner("Writing satire..."):
                resp = requests.post(f"{API_URL}/satirize", json={
                    "title": article["title"],
                    "description": article.get("description") or "",
                    "style": style
                })
                satirical_text = resp.json()["satirical_version"]
                st.success(satirical_text)