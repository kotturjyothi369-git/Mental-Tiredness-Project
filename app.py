import streamlit as st
import pandas as pd
import pickle
import os

# ── Page config ───────────────────────────────────────────
st.set_page_config(
    page_title="Mental Tiredness Predictor",
    page_icon="🧠",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────
st.markdown("""
<style>
.stApp { background: #f0f4f8; }
header[data-testid="stHeader"] { background: transparent; }

.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    text-align: center;
    margin-bottom: 2rem;
    color: white;
}
.hero h1 { font-size: 2.8rem; font-weight: 800; margin: 0; letter-spacing: -1px; }
.hero p  { font-size: 1.1rem; opacity: 0.85; margin: 0.5rem 0 0; }

.section-card {
    background: white;
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
.section-title {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #667eea;
    margin-bottom: 1rem;
}

.stSlider > div > div > div { background: #667eea !important; }

div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 2rem !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
    width: 100% !important;
    transition: transform 0.1s;
    box-shadow: 0 4px 15px rgba(102,126,234,0.4) !important;
}
div[data-testid="stButton"] > button:hover { transform: translateY(-2px); }

.result-box {
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    margin-top: 1.5rem;
}
.result-low    { background: #d4edda; border: 2px solid #28a745; }
.result-medium { background: #fff3cd; border: 2px solid #ffc107; }
.result-high   { background: #f8d7da; border: 2px solid #dc3545; }
.result-score  { font-size: 4rem; font-weight: 800; line-height: 1; }
.result-label  { font-size: 1.2rem; font-weight: 600; margin-top: 0.5rem; }
.result-sub    { font-size: 0.9rem; opacity: 0.75; margin-top: 0.25rem; }

.gauge-wrap { background: #e9ecef; border-radius: 50px; height: 14px; margin-top: 1rem; overflow: hidden; }
.gauge-fill { height: 100%; border-radius: 50px; transition: width 0.6s ease; }

label { font-weight: 600 !important; color: #2d3748 !important; }
.stSelectbox > div > div { border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)

# ── Categorical encodings ─────────────────────────────────
# These must match EXACTLY how the training data was encoded.
# If your model was trained with different values, adjust these maps.
MOOD_MAP = {
    "Very Bad":  0,
    "Bad":       1,
    "Neutral":   2,
    "Good":      3,
    "Excellent": 4,
}

WORK_TYPE_MAP = {
    "Administrative": 0,
    "Creative":       1,
    "Managerial":     2,
    "Repetitive":     3,
    "Technical":      4,
}
