import streamlit as st
import requests
import re
from datetime import datetime

API_URL = "https://satiric-news.onrender.com"  # your local backend

st.set_page_config(page_title="PonnyMedia 🦄", page_icon="🦄", layout="wide")

def clean_satire_text(text):
    if not text:
        return ""
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    return text.strip()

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
    margin-bottom: 16px;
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
div[data-testid="stMarkdownContainer"] img.lead-image {
    width: 100% !important;
    height: 320px !important;
    object-fit: cover !important;
    border-radius: 8px !important;
    margin-bottom: 8px !important;
    display: block !important;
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
div[data-testid="stMarkdownContainer"] .article-card img {
    width: 100% !important;
    height: 140px !important;
    object-fit: cover !important;
    border-radius: 6px !important;
    margin-bottom: 10px !important;
    display: block !important;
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
.original-headline {
    font-size: 11px;
    color: #aaa;
    margin-top: 6px;
    font-style: italic;
}
.original-headline a {
    color: #aaa;
    text-decoration: underline;
}
.original-headline a:hover {
    color: #d90429;
}
div[data-testid="stHorizontalBlock"] div[role="radiogroup"] {
    gap: 6px;
    flex-wrap: wrap;
}
div[role="radiogroup"] label {
    background-color: #f5f5f5;
    padding: 8px 18px;
    border-radius: 20px;
    border: 1px solid #e0e0e0;
    cursor: pointer;
    margin: 0 !important;
}
div[role="radiogroup"] label:has(input:checked) {
    background-color: #d90429;
    border-color: #d90429;
}
div[role="radiogroup"] label:has(input:checked) p {
    color: white !important;
    font-weight: 600;
}
div[role="radiogroup"] > div:first-child {
    display: none;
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

# ---------- TAB BAR + PERSONA SELECTOR ----------
CATEGORY_LABELS = {
    "general": "🏠 Home",
    "sports": "🏏 Sports",
    "entertainment": "🎬 Entertainment",
    "business": "💼 Business",
    "technology": "💻 Tech",
    "politics": "🏛️ Politics"
}

STYLE_LABELS = {
    "prime_time_panic": "🔥 Prime Time Panic",
    "gupshup_junction": "👅 Gupshup Junction",
    "open_mic_ollie": "🎤 Open Mic Ollie",
    "graha_gyan": "🔮 Graha Gyan"
}

col_tabs, col_style, col_refresh = st.columns([3, 1.5, 1])
with col_tabs:
    category = st.radio(
        "Beat",
        list(CATEGORY_LABELS.keys()),
        horizontal=True,
        label_visibility="collapsed",
        format_func=lambda x: CATEGORY_LABELS[x]
    )
with col_style:
    style = st.selectbox(
        "✍️ Satire style",
        list(STYLE_LABELS.keys()),
        format_func=lambda x: STYLE_LABELS[x],
        label_visibility="collapsed"
    )
with col_refresh:
    fetch = st.button("🔄 Refresh", use_container_width=True)

# ---------- FETCH + AUTO-SATIRIZE ----------
cache_key = f"ponified_{category}_{style}"

if fetch or cache_key not in st.session_state:
    with st.spinner("🦄 Dispatching correspondents and ponifying the news..."):
        response = requests.get(f"{API_URL}/headlines", params={"category": category, "page_size": 6})

        if response.status_code != 200:
            st.session_state[cache_key] = []
            st.session_state[f"{cache_key}_error"] = (
                f"Couldn't fetch headlines right now (server said: {response.status_code}). "
                "This usually means the free news API quota ran out for today — try again later, "
                "or switch tabs to see if a different beat still works."
            )
        else:
            real_headlines = response.json()
            ponified = []
            for article in real_headlines:
                try:
                    resp = requests.post(f"{API_URL}/satirize", json={
                        "title": article["title"],
                        "description": article.get("description") or "",
                        "style": style
                    }, timeout=15)
                    resp.raise_for_status()
                    satire_text = clean_satire_text(resp.json().get("satirical_version", ""))
                    if not satire_text:
                        satire_text = f"[Ponification failed] {article['title']}"
                except Exception:
                    satire_text = f"[Ponification failed] {article['title']}"

                ponified.append({
                    "satire_title": satire_text,
                    "real_title": article["title"],
                    "source": article["source"],
                    "image": article.get("image"),
                    "url": article.get("url")
                })
            st.session_state[cache_key] = ponified
            st.session_state[f"{cache_key}_error"] = None

articles = st.session_state.get(cache_key, [])
fetch_error = st.session_state.get(f"{cache_key}_error")

# ---------- RENDER ----------
if fetch_error:
    st.error(fetch_error)
elif not articles:
    st.info("No headlines found for this beat — try another tab.")
else:
    lead = articles[0]
    st.markdown('<span class="badge">TOP STORY</span>', unsafe_allow_html=True)

    lead_img_col, lead_text_col = st.columns([1, 1.3])
    with lead_img_col:
        if lead.get("image"):
            st.markdown(f'<img src="{lead["image"]}" class="lead-image">', unsafe_allow_html=True)
    with lead_text_col:
        st.markdown(f'<div class="article-title" style="font-size:24px;">{lead["satire_title"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="article-source">Source: {lead["source"]}</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="original-headline">🦄 Ponified from: <a href="{lead["url"]}" target="_blank">"{lead["real_title"]}"</a></div>',
            unsafe_allow_html=True
        )

    st.markdown("---")
    st.markdown('<span class="badge">MORE STORIES</span>', unsafe_allow_html=True)

    cols = st.columns(3)
    for i, article in enumerate(articles[1:]):
        with cols[i % 3]:
            image_html = f'<img src="{article["image"]}">' if article.get("image") else ""
            st.markdown(f"""
            <div class="article-card">
                {image_html}
                <div class="article-title">{article['satire_title']}</div>
                <div class="article-source">Source: {article['source']}</div>
                <div class="original-headline">🦄 Ponified from: <a href="{article['url']}" target="_blank">"{article['real_title']}"</a></div>
            </div>
            """, unsafe_allow_html=True)

st.markdown("---")
st.caption("🦄 PonnyMedia is a satire project. No unicorns, journalists, or facts were harmed in the making of this app.")