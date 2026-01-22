import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("IPL Batter Analysis Dashboard")

# Load data
df = pd.read_csv("IPL2025Batters.csv")


# Sidebar - Team filter
team = st.sidebar.multiselect(
    "Select Team",
    df["Team"].unique(),
    df["Team"].unique()
)

# Filter data
filtered_df = df[df["Team"].isin(team)]

st.subheader("Filtered IPL Batter Data")
st.dataframe(filtered_df)

# Bar chart
st.subheader("Runs by Player")

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(filtered_df["Player Name"], filtered_df["Runs"])
ax.set_xlabel("Player")
ax.set_ylabel("Runs")
ax.set_xticklabels(filtered_df["Player Name"], rotation=90)

st.pyplot(fig)