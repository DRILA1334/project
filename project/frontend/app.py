import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("📰 Tech News Dashboard")

# Fetch articles
if st.button("Refresh Articles"):
    requests.post(f"{API_URL}/scrape")

articles = requests.get(f"{API_URL}/articles").json()
df = pd.DataFrame(articles, columns=["id", "title", "link", "date"])

# Display articles
st.subheader("Articles")
for _, row in df.iterrows():
    st.markdown(f"- [{row['title']}]({row['link']}) ({row['date']})")

# Search
keyword = st.text_input("Search articles")
if keyword:
    results = requests.get(f"{API_URL}/search?q={keyword}").json()
    st.write(pd.DataFrame(results, columns=["id", "title", "link", "date"]))

# Visualization
st.subheader("Articles per Day")
chart_data = df.groupby("date").size().reset_index(name="count")
st.bar_chart(chart_data.set_index("date"))