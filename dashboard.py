import streamlit as st
from Streaming import extract_weather


if __name__ == "__main__":
    data = extract_weather(max_events=100)
    st.write(data)

