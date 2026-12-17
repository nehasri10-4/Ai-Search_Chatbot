
import streamlit as st
from SearchAgent import Search_agent_result
import asyncio

st.set_page_config(page_title="Search Chatbot")

st.title("🤖 AI Search Chatbot")

prompt = st.text_input("Enter your query")

if st.button("Search"):

    if prompt.strip():

        with st.spinner("Searching..."):
            response = asyncio.run(Search_agent_result(prompt))

            st.write(response.output)