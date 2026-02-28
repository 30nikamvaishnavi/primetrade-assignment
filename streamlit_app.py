# Streamlit Dashboard for Trader Analysis
# Save this as app.py and run: streamlit run app.py

import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
@st.cache_data
def load_data():
    merged_df = pd.read_csv('merged_data.csv')
    return merged_df

st.title(" Trader Behavior Dashboard")

# Load data
merged_df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
sentiment = st.sidebar.multiselect(
    "Market Sentiment",
    options=merged_df['classification'].unique(),
    default=merged_df['classification'].unique()
)

# Filter data
filtered_df = merged_df[merged_df['classification'].isin(sentiment)]

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Trades", len(filtered_df))
col2.metric("Win Rate", f"{filtered_df['is_win'].mean():.2%}")
col3.metric("Avg PnL", f"${filtered_df['Closed PnL'].mean():.2f}")

# Charts
st.subheader("PnL by Sentiment")
fig = px.box(filtered_df, x='classification', y='Closed PnL')
st.plotly_chart(fig)

st.subheader("Win Rate by Sentiment")
win_rate = filtered_df.groupby('classification')['is_win'].mean().reset_index()
fig2 = px.bar(win_rate, x='classification', y='is_win')
st.plotly_chart(fig2)

st.subheader("Trade Size Distribution")
fig3 = px.histogram(filtered_df, x='Size USD', nbins=50)
st.plotly_chart(fig3)
