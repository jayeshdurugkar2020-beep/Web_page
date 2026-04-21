import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Abyssal Light",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Read the HTML file
with open("unique_webpage.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Render the custom HTML inside Streamlit, expanding to full height
components.html(html_content, height=2000, scrolling=True)
