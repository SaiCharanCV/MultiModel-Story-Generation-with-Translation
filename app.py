import streamlit as st
from src.input.preprocess_input import processing
from src.input.user_input import userinput
from src.models.story_model_loader import ModelLoader
from mlx_lm import generate

st.set_page_config(page_title="Story Generator", layout="centered")

st.title("📘 Story Generator using Metallama Finetune")
st.write("Enter your inputs below and generate AI-powered stories.")

# User input fields
title = st.text_input("Title", placeholder="Enter the title of the story")
theme = st.text_input("Theme", placeholder="e.g., Adventure, Romance, Sci-fi")

style = st.text_input("Writing Style", placeholder="e.g., Formal, Creative, Humorous")

# Button to trigger model
if st.button("Generate Story"):
    with st.spinner("Loading model... Please wait"):
        try:
            # Load model and tokenizer
            model_loader = ModelLoader()

            st.success("Model loaded successfully!")

            # Preprocess input
            preprocess = processing(
                style=style,
                theme=theme,
                title=title
            )

            # Generate output
            st.info("Generating story...")
            output = generate(
                model_loader.story_model,
                model_loader.story_tokenisor,
                preprocess.processed_input,
                max_tokens=700
            )

            # Display output
            st.subheader("✨ Generated Story")
            st.write(output)

        except Exception as e:
            st.error(f"Error: {e}")

