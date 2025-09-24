import streamlit as st
import requests

st.set_page_config(page_title="Recipe Chatbot", page_icon="🍳")
st.title(" Recipe Chatbot")

st.write("Enter your ingredients and get a recipe suggestion!")

# Input box for ingredients
ingredients = st.text_input("Enter ingredients (comma-separated):")

if st.button("Get Recipe"):
    if ingredients.strip() == "":
        st.warning("Please enter some ingredients.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/ask", json={"ingredients": ingredients}
            )
            if response.ok:
                recipe = response.json().get("recipe", "No recipe found.")
                st.subheader("Suggested Recipe:")
                st.write(recipe)
            else:
                st.error(f"Error {response.status_code}: {response.text}")
        except requests.exceptions.RequestException as e:
            st.error(f"Connection Error: {e}")
