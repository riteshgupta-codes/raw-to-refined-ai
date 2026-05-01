# 🎬 Movie Information Extractor (LLM + LangChain)

## 📌 Overview

This project is a **production-style AI pipeline** that converts **unstructured text (raw data)** into **structured data (JSON format)** using:

* Large Language Models (Mistral)
* LangChain (LCEL pipeline)
* Pydantic (schema validation)
* Streamlit (UI)

---

## 🚨 The Real Business Problem

### ❌ Problem: Unstructured Data Everywhere

In real-world systems, most data is **unstructured**, such as:

* Movie descriptions
* Customer reviews
* Emails
* PDFs, blogs, articles

Example (Raw Data):

```
Inception is a 2010 sci-fi movie directed by Christopher Nolan starring Leonardo DiCaprio...
```

👉 This format is **human-readable but NOT machine-friendly**.

### ⚠️ Why This Is a Problem

Companies cannot directly use raw text for:

* Analytics
* Search & filtering
* Recommendations
* Dashboards
* Automation

Because machines need **structured data** like:

```json
{
  "title": "Inception",
  "release_year": 2010,
  "genre": ["Sci-Fi"],
  "director": "Christopher Nolan"
}
```

---

## 💼 Business Impact

This project solves key industry problems:

### 1. 📊 Data Standardization

Convert messy text → clean structured schema

### 2. 🔍 Better Search & Filtering

Example:

* "Find all Sci-Fi movies after 2010"

### 3. 🤖 Automation

* Auto-fill databases
* Reduce manual data entry

### 4. 📈 Analytics & Insights

* Trend analysis
* Recommendation systems

### 5. ⚡ Faster Data Pipelines

* Extract information from large volumes of text instantly

---

## 🧠 Solution Approach

We use an **LLM-powered extraction pipeline**:

```
User Input (Paragraph)
        ↓
Prompt Engineering
        ↓
Mistral LLM
        ↓
Pydantic Parser (Validation)
        ↓
Structured Output (Movie Object)
```

---

## 🏗️ Tech Stack

* **LLM**: Mistral (mistral-small-2506)
* **Framework**: LangChain (LCEL)
* **Validation**: Pydantic
* **UI**: Streamlit
* **Language**: Python

---

## ⚙️ Features

* Extracts structured movie data from any paragraph
* Schema validation using Pydantic
* Deterministic output (temperature=0)
* Clean UI using Streamlit
* Error handling for invalid outputs

---

## 📂 Project Structure

```
├── app.py              # Streamlit UI
├── main.py             # Core extraction logic
├── .env                # API keys
├── requirements.txt    # Dependencies
└── README.md
```

---

## 🚀 Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-url>
cd movie-extractor
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add API Key

Create a `.env` file:

```
MISTRAL_API_KEY=your_api_key_here
```

### 5. Run the app

```
streamlit run app.py
```

---

## 🧪 Example Input

```
Inception is a 2010 science fiction movie directed by Christopher Nolan. It stars Leonardo DiCaprio and has a rating of 8.8.
```

## ✅ Example Output

```json
{
  "title": "Inception",
  "release_year": 2010,
  "genre": ["Science Fiction"],
  "director": "Christopher Nolan",
  "cast": ["Leonardo DiCaprio"],
  "rating": 8.8,
  "summary": "A thief enters dreams to steal secrets."
}
```

---

## 🔐 Validation Layer

Using Pydantic ensures:

* Correct data types
* Constraints (e.g., rating between 0–10)
* Reliable outputs for production systems

---

## ⚡ Why This Is Production-Ready

* Uses **LCEL chaining (prompt | model | parser)**
* Handles errors gracefully
* Ensures schema validation
* Modular and scalable design

---

## 🚀 Future Improvements

* Support multiple movies extraction (List[Movie])
* Add file upload (PDF, TXT)
* Integrate with database (MongoDB/PostgreSQL)
* Add REST API (FastAPI)
* Deploy on cloud (AWS/GCP)

---



## 📜 License

MIT License

---

## 🙌 Author

Built for learning and production-level understanding of LLM pipelines.
