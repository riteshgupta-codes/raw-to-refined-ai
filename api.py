from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# Load env variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Movie Extractor API",
    description="Extract structured movie data from unstructured text using LLM",
    version="1.0.0"
)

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

# Request schema
class MovieRequest(BaseModel):
    paragraph: str

# Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an information extraction system.
Extract movie details strictly in JSON format.

{format_instructions}
"""),
    ("human", "{paragraph}")
])

# Chain
chain = prompt | model | parser


# ---------------- API ROUTES ---------------- #

@app.get("/")
def home():
    return {"message": "Movie Extractor API is running 🚀"}


@app.post("/extract", response_model=Movie)
def extract_movie(data: MovieRequest):
    try:
        result = chain.invoke({
            "paragraph": data.paragraph,
            "format_instructions": parser.get_format_instructions()
        })
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))