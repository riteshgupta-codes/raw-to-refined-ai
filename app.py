# Simple and attractive UI using Streamlit for your Movie Extractor

# Run this file using:
# streamlit run app.py

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# Load environment variables
load_dotenv()

# Initialize model
model = ChatMistralAI(
    model='mistral-small-2506',
    temperature=0
)

# Define schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float] = Field(None, ge=0, le=10)
    summary: str

# Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ('system', """
You are an information extraction system.
Extract movie details strictly in JSON format.

{format_instructions}
"""),
    ("human", "{paragraph}")
])

# Chain
chain = prompt | model | parser

# ---------------- UI ----------------
st.set_page_config(page_title="🎬 Movie Extractor", layout="centered")

st.title("🎬 Movie Information Extractor")
st.markdown("Extract structured movie details from any paragraph using AI.")

# Input box
user_input = st.text_area("Enter movie paragraph:", height=200)

# Button
if st.button("Extract Movie Info"):
    if user_input.strip() == "":
        st.warning("Please enter a paragraph.")
    else:
        with st.spinner("Extracting..."):
            try:
                result = chain.invoke({
                    "paragraph": user_input,
                    "format_instructions": parser.get_format_instructions()
                })

                st.success("Extraction Complete!")

                # Display nicely
                st.subheader("📌 Extracted Data")
                st.json(result.model_dump())

                # Pretty view
                st.subheader("🎥 Movie Summary")
                st.write(f"**Title:** {result.title}")
                st.write(f"**Year:** {result.release_year}")
                st.write(f"**Genre:** {', '.join(result.genre)}")
                st.write(f"**Director:** {result.director}")
                st.write(f"**Cast:** {', '.join(result.cast)}")
                st.write(f"**Rating:** {result.rating}")
                st.write(f"**Summary:** {result.summary}")

            except Exception as e:
                st.error("Error occurred while parsing output.")
                st.text(str(e))

# Footer
st.markdown("---")
st.caption("Built with LangChain + Mistral AI")
