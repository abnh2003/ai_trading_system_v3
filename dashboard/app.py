import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import plotly.graph_objects as go
from core.data_agent import DataAgent

st.set_page_config(layout="wide")
st.title("🏦 AI Trading Dashboard")

data_agent = DataAgent()
df = data_agent.fetch()

fig = go.Figure(data=[go.Candlestick(
    x=df['time'],
    open=df['open'],
    high=df['high'],
    low=df['low'],
    close=df['close']
)])

st.plotly_chart(fig, use_container_width=True)

st.metric("System Status", "Running")