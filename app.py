from dotenv import load_dotenv
from PIL import Image
import streamlit as st
from google import genai
import os

# Load API key
load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Gemini response function
def get_gemini_response(prompt_text, image):

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=[
            prompt_text,
            image   # ✅ directly pass PIL image
        ],
    )

    return response.text


# ------------------ STREAMLIT UI ------------------

st.set_page_config(page_title="Invoice Extractor")

st.header("Gemini Invoice Application")

user_input = st.text_input("Ask something about the invoice:")

uploaded_file = st.file_uploader(
    "Choose an invoice image...",
    type=["jpg", "jpeg", "png"]
)

image = None

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width=400)

submit = st.button("Tell me about the invoice")

system_prompt = """
You are an expert in understanding invoices.
Analyze the given invoice image carefully and answer the user's question.
"""

if submit:
    if uploaded_file is not None:

        final_prompt = system_prompt + "\nUser Question: " + user_input

        response = get_gemini_response(final_prompt, image)

        st.subheader("The Response is")
        st.write(response)

    else:
        st.warning("Please upload an image before clicking the button.")
