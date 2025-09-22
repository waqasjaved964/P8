# app.py
import streamlit as st
import pandas as pd
import numpy as np

# Page configuration (must be first Streamlit command)
st.set_page_config(
    page_title="My First Streamlit App",
    page_icon="🚀",
    layout="wide"
)

# Title and headers
st.title("🚀 My First Streamlit App")
st.header("Welcome to Streamlit Basics!")
st.subheader("Let's explore some widgets and features")

# Sidebar
st.sidebar.title("Navigation Panel")
st.sidebar.write("Use these controls to interact with the app")

# Text input
name = st.text_input("Enter your name:", "John Doe")

# Button with action
if st.button("Say Hello"):
    st.write(f"Hello, {name}! 👋")

# Slider
age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old")

# Selectbox
country = st.selectbox(
    "Choose your country:",
    ["USA", "India", "UK", "Canada", "Australia"]
)

# Checkbox
if st.checkbox("Show advanced options"):
    st.write("🎉 Advanced features unlocked!")
    favorite_color = st.color_picker("Pick your favorite color", "#00f900")
    st.write(f"Your favorite color is: {favorite_color}")

# File uploader
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("📊 Data Preview:")
    st.dataframe(df.head())

    # Show basic stats
    st.write("📈 Basic Statistics:")
    st.write(df.describe())

# Columns layout
col1, col2 = st.columns(2)

with col1:
    st.header("Column 1")
    st.write("This is the left column")
    # Radio buttons
    option = st.radio(
        "Choose an option:",
        ("Option A", "Option B", "Option C")
    )

with col2:
    st.header("Column 2")
    st.write("This is the right column")
    st.write(f"You selected: **{option}**")

# Progress bar
import time

if st.button("Start Simulation"):
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i in range(100):
        progress_bar.progress(i + 1)
        status_text.text(f"Progress: {i + 1}%")
        time.sleep(0.05)

    status_text.text("✅ Simulation complete!")

# Display code
with st.expander("💻 Show the code for this section"):
    st.code('''
if st.button("Start Simulation"):
    progress_bar = st.progress(0)
    for i in range(100):
        progress_bar.progress(i + 1)
        time.sleep(0.05)
    ''', language='python')

# Data visualization
st.header("📊 Sample Data Visualization")

# Create sample data
chart_data = pd.DataFrame(
    np.random.randn(50, 3),
    columns=['A', 'B', 'C']
)

# Line chart
st.line_chart(chart_data)

# Area chart
st.area_chart(chart_data)

# Map visualization
st.header("🗺️ Map Example")
map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon']
)
st.map(map_data)

# Success message
st.success("🎉 Congratulations! You've created your first Streamlit app!")
st.info("💡 Tip: Run this with 'streamlit run app.py'")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")
