from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
from google import genai

# Create Gemini Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to get Gemini response
def get_gemini_response(question, prompt):
    full_prompt = prompt[0] + "\n\nQuestion: " + question

    response = client.models.generate_content(
        model="gemini-1.5-flash",   # You can also use gemini-1.5-pro
        contents=full_prompt
    )

    return response.text.strip()


# Function to execute SQL query
def read_sql_query(sql, db):
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()
        return rows
    except Exception as e:
        return f"Error: {e}"


# Prompt
prompt = [
    """
    You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns:
    NAME, CLASS, SECTION.

    Example 1:
    How many entries of records are present?
    SELECT COUNT(*) FROM STUDENT;

    Example 2:
    Tell me all the students studying in Data Science class?
    SELECT * FROM STUDENT WHERE CLASS="Data Science";

    Do not include ``` or the word SQL in the output.
    """
]


# Streamlit UI
st.set_page_config(page_title="AI SQL Assistant")
st.header("Gemini App To Retrieve SQL Data")

question = st.text_input("Ask your database question:")
submit = st.button("Ask")

if submit and question:
    # Generate SQL
    sql_query = get_gemini_response(question, prompt)

    st.subheader("Generated SQL Query:")
    st.code(sql_query)

    # Execute SQL
    result = read_sql_query(sql_query, "student.db")

    st.subheader("Query Result:")

    if isinstance(result, str):
        st.error(result)
    else:
        if len(result) == 0:
            st.info("No data found.")
        else:
            for row in result:
                st.write(row)
