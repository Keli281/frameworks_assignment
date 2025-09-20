# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Set the page title
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
# Add a title and description
st.title("📊 CORD-19 Data Explorer")
st.write("""
This is a simple interactive app to explore the **COVID-19 Open Research Dataset (CORD-19)** metadata.
Use the controls below to filter the data and see different visualizations.
""")

# --- Load the Data --- 
# We use @st.cache_data to only load the data once and cache it, making the app fast.
@st.cache_data
def load_data():
    df = pd.read_csv('cleaned_data.csv')
    # Convert 'publish_time' back to datetime after loading from CSV
    df['publish_time'] = pd.to_datetime(df['publish_time'])
    return df

# Load the data
df = load_data()

# --- Sidebar for Filters ---
st.sidebar.header("Filters")
# Year range slider
year_range = st.sidebar.slider(
    "Select Publication Year Range",
    min_value=int(df['publication_year'].min()),
    max_value=int(df['publication_year'].max()),
    value=(2020, 2021) # Default range
)
# Filter the dataframe based on the selected year range
filtered_df = df[(df['publication_year'] >= year_range[0]) & (df['publication_year'] <= year_range[1])]

# --- Main Area: Display Visualizations ---
st.header("Visualizations")

# 1. Show filtered dataset size
st.write(f"Number of papers in selected range: **{len(filtered_df):,}**")

# Create two columns for layout
col1, col2 = st.columns(2)

with col1:
    # 2. Plot Publications Over Time
    st.subheader("Publications Over Time")
    if filtered_df.empty:
        st.warning("No data available for the selected year range.")
    else:
        year_counts = filtered_df['publication_year'].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(year_counts.index, year_counts.values)
        ax.set_title(f'Publications from {year_range[0]} to {year_range[1]}')
        ax.set_xlabel('Year')
        ax.set_ylabel('Count')
        st.pyplot(fig)

with col2:
    # 3. Show Top Journals for the filtered range
    st.subheader("Top Journals")
    if filtered_df.empty:
        st.warning("No data available for the selected year range.")
    else:
        top_journals_filtered = filtered_df['journal'].value_counts().head(10)
        st.bar_chart(top_journals_filtered)

# 4. Show a sample of the data itself
st.subheader("Sample of the Data")
st.dataframe(filtered_df[['title', 'journal', 'publish_time']].head(10))

# 5. Show static visualizations from analysis
st.header("Pre-generated Analysis Visualizations")
st.write("The following charts were generated from the complete dataset:")

# Create two columns for the images
col3, col4 = st.columns(2)

with col3:
    st.image('media/papers_per_year.png', caption='Publications by Year')
    st.image('media/common_words.png', caption='Most Frequent Words in Titles')

with col4:
    st.image('media/top_journals.png', caption='Top Journals')
    st.image('media/wordcloud.png', caption='Title Word Cloud')