# 🚀 LLM Info Extractor

An AI-powered information extraction system that converts unstructured natural language into structured, validated JSON using **LangChain**, **Mistral AI**, and **Pydantic Output Parsers**. The application demonstrates how Large Language Models (LLMs) can reliably extract structured information from free-form text through schema-guided prompting and validation.

---

## 🚀 Features

- 🤖 LLM-powered information extraction
- 📄 Converts unstructured text into structured JSON
- 📋 Schema validation using Pydantic
- 🧠 Prompt engineering with LangChain
- ⚡ Structured output parsing
- 🎨 Interactive Streamlit interface
- 📊 Clean visualization of extracted information

---

## 🧠 AI Workflow

```
User Input
      │
      ▼
Prompt Template
      │
      ▼
Mistral LLM
      │
      ▼
Pydantic Output Parser
      │
      ▼
Validated Python Object
      │
      ▼
Structured JSON Output
```

---

## 🛠 Tech Stack

### Programming Language

- Python

### Generative AI

- LangChain
- Mistral AI
- Prompt Engineering

### Structured Output

- Pydantic
- PydanticOutputParser
- JSON Serialization

### Frontend

- Streamlit

### Environment

- Python Dotenv

---

## 📚 AI Concepts Demonstrated

- Large Language Models (LLMs)
- Prompt Engineering
- Structured Output Generation
- Output Parsing
- Schema Validation
- Information Extraction
- Natural Language Processing
- Conversational AI

---

## 📂 Project Structure

```
Structured-AI-Extractor/
│
├── UIcore.py             # Streamlit Application
├── core.py               # CLI Version
├── .env                  # Environment Variables
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/mishraakshat135/llm-info-extractor
```

### Navigate into the project

```bash
cd llm-info-extractor
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
MISTRAL_API_KEY=your_api_key
```

### Run the application

```bash
python -m streamlit run UIcore.py
```

---

## 💡 Example Use Case

Input:

```
Christopher Nolan's Interstellar, released in 2014, is a science fiction film starring Matthew McConaughey, Anne Hathaway, and Jessica Chastain.
```

Output:

```json
{
  "title": "Interstellar",
  "release_year": 2014,
  "genre": [
    "Science Fiction"
  ],
  "director": "Christopher Nolan",
  "cast": [
    "Matthew McConaughey",
    "Anne Hathaway",
    "Jessica Chastain"
  ],
  "rating": null,
  "summary": "A science fiction film about humanity's search for a new home beyond Earth."
}
```
### Live Demo : https://llm-info-extractor-dbhdty5s7hcyi9qw9hjbfa.streamlit.app/
---

## 🎯 Future Improvements

- Multiple extraction templates
- Resume information extraction
- Invoice parsing
- Medical report extraction
- Research paper summarization
- PDF document support
- Multiple LLM providers (OpenAI, Gemini, Claude)
- Export to CSV, YAML, and Markdown
- Download extracted JSON

---

## 📖 Skills Demonstrated

- Generative AI
- LangChain
- Prompt Engineering
- Large Language Models (LLMs)
- Structured Output Parsing
- Pydantic
- Schema Validation
- Information Extraction
- Streamlit
- Python

---

## 👨‍💻 Author

**Akshat Mishra**

B.Tech in Data Science & Artificial Intelligence  
Thapar Institute of Engineering & Technology

---

⭐ If you found this project useful, consider giving it a star!
