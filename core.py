# Load environment variables (like API keys from .env file)
from dotenv import load_dotenv

# Used to create structured prompts (system + human messages)
from langchain_core.prompts import ChatPromptTemplate

# Pydantic is used to define schema (structure + validation)
from pydantic import BaseModel, Field

# Typing helpers for lists and optional fields
from typing import List, Optional

# Converts LLM output into structured Pydantic object
from langchain_core.output_parsers import PydanticOutputParser

# Mistral LLM integration
from langchain_mistralai import ChatMistralAI


# Load environment variables (e.g., MISTRAL_API_KEY)
load_dotenv()


# Initialize the LLM model
model = ChatMistralAI(
    model='mistral-small-2506',  # Model name
    temperature=0                # 0 = deterministic (important for structured output)
)


# Define schema for expected output using Pydantic
class Movie(BaseModel):
    title: str                        # Required field
    release_year: Optional[int]       # Optional integer
    genre: List[str]                 # List of genres
    director: Optional[str]          # Optional director name
    cast: List[str]                  # List of actors
    rating: Optional[float] = Field(None, ge=0, le=10)  
    # Rating must be between 0 and 10 (validation applied)
    summary: str                     # Movie summary


# Create parser that will convert LLM output → Movie object
parser = PydanticOutputParser(pydantic_object=Movie)


# Create prompt template with system + human messages
prompt = ChatPromptTemplate.from_messages([

    # System message defines behavior of LLM
    ('system', """
You are an information extraction system.
Extract movie details strictly in JSON format.

{format_instructions}  # Injects schema instructions dynamically
"""),

    # Human message contains user input paragraph
    ("human", "{paragraph}")
])


# Take paragraph input from user
para = input("Give your paragraph: ")


# LCEL Chain (LangChain Expression Language)
# Flow: Prompt → Model → Parser
chain = prompt | model | parser


try:
    # Invoke the chain with inputs
    movie_data = chain.invoke({

        "paragraph": para,  # User input text

        # Generates JSON format instructions based on Pydantic schema
        "format_instructions": parser.get_format_instructions()
    })

    # Final structured output (Movie object)
    print(movie_data)

except Exception as e:
    # Error handling (in case model output is invalid or parsing fails)
    print("Error:", e)