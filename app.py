import streamlit as st

from prompt import prompt
from model import llm
from parser import parser

from langfuse.langchain import CallbackHandler

langfuse_handler = CallbackHandler()

chain = prompt | llm | parser

st.title("Expense Categorizer")

expense = st.text_input(
    "Enter Expense Description"
)

if st.button("Categorize"):

    if expense:

        result = chain.invoke(
            {"description": expense},
            config={
                "callbacks": [langfuse_handler]
            }
        )

        st.json(result)