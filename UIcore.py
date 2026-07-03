import streamlit as st
from dotenv import load_dotenv
from typing import List, Optional

from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# ---------------- Load Environment ----------------

load_dotenv()

# ---------------- LLM ----------------

model = ChatMistralAI(
    model="mistral-small-2603"
)

# ---------------- Pydantic Schema ----------------

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


# ---------------- Output Parser ----------------

parser = PydanticOutputParser(pydantic_object=Movie)

# ---------------- Prompt ----------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
Extract movie information from the given paragraph.

{format_instructions}
""",
        ),
        (
            "human",
            "{paragraph}",
        ),
    ]
)

# ---------------- Streamlit UI ----------------

st.set_page_config(
    page_title="🎬 Movie Information Extractor",
    page_icon="🎬",
    layout="centered",
)

st.markdown(
    """
    <h1 style='text-align:center;'>🎬 Movie Information Extractor</h1>
    <p style='text-align:center;color:gray;font-size:18px;'>
        Extract structured movie information from any paragraph using AI.
    </p>
    """,
    unsafe_allow_html=True,
)

st.divider()

paragraph = st.text_area(
    "📝 Movie Paragraph",
    height=220,
    placeholder="Paste any movie description here..."
)

if st.button("✨ Extract Information", use_container_width=True):

    if not paragraph.strip():
        st.warning("⚠️ Please enter a movie paragraph.")
        st.stop()

    final_prompt = prompt.invoke(
        {
            "paragraph": paragraph,
            "format_instructions": parser.get_format_instructions(),
        }
    )

    with st.spinner("🤖 Extracting movie information..."):

        response = model.invoke(final_prompt)

        movie_data = parser.parse(response.content)

    st.success("✅ Movie information extracted successfully!")

    st.divider()

    st.subheader("🎥 Movie Details")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📌 Title", movie_data.title)

        st.metric(
            "📅 Release Year",
            movie_data.release_year if movie_data.release_year else "N/A",
        )

    with col2:

        st.metric(
            "⭐ Rating",
            movie_data.rating if movie_data.rating else "N/A",
        )

        st.metric(
            "🎬 Director",
            movie_data.director if movie_data.director else "N/A",
        )

    st.markdown("### 🎭 Genres")

    for genre in movie_data.genre:
        st.write(f"• {genre}")

    st.markdown("### 👥 Cast")

    for actor in movie_data.cast:
        st.write(f"• {actor}")

    st.markdown("### 📝 Summary")

    st.info(movie_data.summary)

    st.divider()

    st.subheader("📄 JSON Output")

    try:
        # Pydantic v2
        st.json(movie_data.model_dump())
    except AttributeError:
        # Pydantic v1
        st.json(movie_data.dict())