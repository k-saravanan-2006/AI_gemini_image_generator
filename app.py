from dotenv import load_dotenv
from PIL import Image
import streamlit as st
import google.generativeai as genai
import os


load_dotenv()

genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input,image,prompt):
    model = genai.GenerativeModel('gemini-1.5-pro')
    response = model.generate_content([input,image[0],prompt])
    return response.text


def input_imaage_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_path = [
            {
                "mime_type":uploaded_file.type,
                "data":bytes_data
            }
        ]
        return image_path
    else:
        raise FileNotFoundError("No file uploaded")
    
st.set_page_config(page_title="Invoice Extractor")

st.header("Gemini Application")
input = st.text_input("Input Prompt: ",key="input")
uploaded_file = st.file_uploader("Choose an image...",type=["jpg","jpeg","png"])
image=""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image,caption="uploaded Image.",use_column_width=True)

submit = st.button("Tell me about the invoice")

input_prompt = """
 You are an expert in understanding invoice. You will
 recieve input image as invoice and you will have to 
 answer questions based on the input image.
"""

if submit:
    image_data = input_imaage_setup(uploaded_file)
    response = get_gemini_response(input_prompt,image_data,input)

    st.subheader("The Response is")
    st.write(response)