import streamlit as st
import requests
from datetime import datetime

API_URL = "https://satiric-news.onrender.com"  # your deployed backend

st.set_page_config(page_title="PonnyMedia 🦄", page_icon="🦄", layout="wide")

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.masthead {
    background: linear-gradient(90deg, #d90429 0%, #ef233c 100%);
    padding: 20px 30px;
    border-radius: 4px;
    margin-bottom: 4px;
}
.masthead h1 {
    color: white;
    font-size: 42px;
    margin: 0;
    font-weight: 900;
    letter-spacing: -1px;
}
.masthead p {
    color: #ffd6d6;
    margin: 2px 0 0 0;
    font-size: 13px;
    font-style: italic;
}
.ticker {
    background-color: #1a1a1a;
    color: #00ff88;
    padding: 8px 20px;
    font-family: monospace;
    font-size: 13px;
    margin-bottom: 20px;
    border-radius: 0 0 4px 4px;
}
.badge {
    display: inline-block;
    background-color: #d90429;
    color: white;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 3px;
    margin-bottom: 6px;
    letter-spacing: 0.5px;
}
.article-card {
    border: 1px solid #e5e5e5;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 16px;
    background-color: white;
    transition: box-shadow 0.2s;
}
.article-card:hover {
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}
.article-title {
    font-size: 17px;
    font-weight: 700;
    color: #1a1a1a;
    margin: 4px 0;
    line-height: 1.3;
}
.article-source {
    font-size: 12px;
    color: #888;
}
.satire-box {
    background-color: #fff8e6;
    border-left: 4px solid #ff9500;
    padding: 14px;
    border-radius: 4px;
    margin-top: 10px;
    font-size: 14px;
    line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)

# ---------- MASTHEAD ----------
now_str = datetime.now().strftime("%B %d, %Y — %I:%M %p IST")
st.markdown(f"""
<div class="masthead">
    <h1>🦄 PonnyMedia</h1>
    <p>All the news that's fit to embellish, exaggerate, and mildly fabricate.</p>
</div>
<div class="ticker">
    ● LIVE — {now_str} — Definitely 100% real journalism happening right now — Sources say "sources are tired" — Breaking: nothing is breaking
</div>
""", unsafe_allow_html=True)

# ---------- CONTROLS ----------
col1, col2, col3 = st.columns([2, 2, 1])
with col1:
    category = st.selectbox("📰 Beat", ["general", "technology", "business", "sports", "entertainment", "health", "science"])
with col2:
    style = st.selectbox("✍️ Satire style", ["deadpan", "sarcastic", "punny"])
with col3:
    st.write("")
    st.write("")
    fetch = st.button("🔄 Refresh Front Page", use_container_width=True)

if fetch or "headlines" not in st.session_state:
    with st.spinner("🦄 Dispatching correspondents (and one unicorn)..."):
        response = requests.get(f"{API_URL}/headlines", params={"category": category, "country": "in", "page_size": 6})
        st.session_state["headlines"] = response.json()

headlines = st.session_state.get("headlines", [])

if not headlines:
    st.info("No headlines found — try a different beat.")
else:
    # Lead story
    lead = headlines[0]
    st.markdown('<span class="badge">TOP STORY</span>', unsafe_allow_html=True)
    st.markdown(f'<div class="article-title" style="font-size:26px;">{lead["title"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="article-source">Source: {lead["source"]}</div>', unsafe_allow_html=True)

    if st.button("🦄 Ponify this story", key="satirize_lead"):
        with st.spinner("Consulting our editorial unicorn..."):
            resp = requests.post(f"{API_URL}/satirize", json={
                "title": lead["title"],
                "description": lead.get("description") or "",
                "style": style
            })
            st.markdown(f'<div class="satire-box">{resp.json()["satirical_version"]}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<span class="badge">MORE STORIES</span>', unsafe_allow_html=True)

    # Grid of remaining stories
    cols = st.columns(3)
    for i, article in enumerate(headlines[1:]):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="article-card">
                <div class="article-title">{article['title']}</div>
                <div class="article-source">Source: {article['source']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🦄 Ponify", key=f"satirize_{i}"):
                with st.spinner("Neighing thoughtfully..."):
                    resp = requests.post(f"{API_URL}/satirize", json={
                        "title": article["title"],
                        "description": article.get("description") or "",
                        "style": style
                    })
                    st.markdown(f'<div class="satire-box">{resp.json()["satirical_version"]}</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption("🦄 PonnyMedia is a satire project. No unicorns, journalists, or facts were harmed in the making of this app.")