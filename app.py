import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from google import genai

from pdf_processor import PDFProcessor
from rag_engine import RAGEngine
from evaluation import RetrievalEvaluator, compare_chunk_sizes

# =====================================================
# NEXUS NOTEWISE AI | MAIN APPLICATION
# =====================================================

load_dotenv()

st.set_page_config(
    page_title="NEXUS NOTEWISE AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# =====================================================
# CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090711, #15112b, #101b2d);
    color: #f5f5ff;
}
[data-testid="stSidebar"] {
    background: #100d20;
    border-right: 1px solid #514078;
}
h1, h2, h3 {
    color: #a78bfa !important;
}
p, label {
    color: #e4e4f7;
}
.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #0891b2);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}
.stButton > button:hover {
    border: 1px solid #c4b5fd;
    color: white;
}
[data-testid="stFileUploader"] {
    background: #1a1730;
    border: 1px dashed #8b5cf6;
    border-radius: 12px;
    padding: 15px;
}
.source-card {
    background: #211b38;
    border-left: 4px solid #22d3ee;
    padding: 12px;
    border-radius: 8px;
    margin-bottom: 10px;
}
.hero {
    background: linear-gradient(110deg, #30205b, #12394b);
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #6551a0;
    margin-bottom: 20px;
}

/* CHAT INPUT - readable question text */
[data-testid="stChatInput"] {
    background: #211b38 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    background: #211b38 !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #22d3ee !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #c4b5fd !important;
    -webkit-text-fill-color: #c4b5fd !important;
}

/* DOCUMENT STATUS - dark readable boxes */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #211b38 !important;
    border: 1px solid #6551a0 !important;
    border-radius: 10px !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] div,
[data-testid="stSidebar"] [data-testid="stAlert"] span {
    color: #ffffff !important;
}

/* General text input visibility */
.stTextInput input,
.stTextArea textarea {
    color: #ffffff !important;
    background: #211b38 !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Sidebar captions */
[data-testid="stSidebar"] .stCaption {
    color: #c4b5fd !important;
}

/* AI CHAT ANSWER TEXT */
[data-testid="stChatMessage"] {
    background: #171329 !important;
    border: 1px solid #514078 !important;
    border-radius: 12px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3 {
    color: #ffffff !important;
}

/* AI answer markdown content */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #ffffff !important;
}

/* Source reference cards */
.source-card {
    background: #211b38 !important;
    color: #ffffff !important;
    border-left: 4px solid #22d3ee;
}

.source-card b,
.source-card small {
    color: #ffffff !important;
}

/* DOCUMENT STATUS MESSAGE */
[data-testid="stAlert"] {
    background-color: #211b38 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* =====================================
   NEXUS NOTEWISE - DOCUMENT MANAGER
===================================== */

/* PDF UPLOAD AREA */
[data-testid="stFileUploader"] {
    background: #211b38 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] div {
    color: #ffffff !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #211b38 !important;
    border: 1px dashed #a78bfa !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: #6d28d9 !important;
    color: #ffffff !important;
    border: none !important;
}

/* DOCUMENT STATUS BOX */
[data-testid="stAlert"] {
    background: #211b38 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* CHAT EMPTY-STATE MESSAGE */
[data-testid="stChatMessage"],
[data-testid="stChatMessageContent"] {
    background: #211b38 !important;
    border: 1px solid #514078 !important;
    border-radius: 12px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div {
    color: #ffffff !important;
}

/* GENERAL INFO MESSAGES */
.stAlert p,
.stAlert div,
.stAlert span {
    color: #ffffff !important;
}

/* FORCE DOCUMENT STATUS TEXT VISIBILITY */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div {
    background-color: #211b38 !important;
    color: #ffffff !important;
}

div[data-testid="stAlert"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* CHAT EMPTY STATE - ALL TEXT */
div[data-testid="stChatMessage"] {
    background-color: #211b38 !important;
    color: #ffffff !important;
}

div[data-testid="stChatMessage"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* GENERAL STREAMLIT INFO CONTAINER */
div[data-testid="stNotificationContentInfo"],
div[data-testid="stNotificationContentInfo"] * {
    background-color: #211b38 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* MARKDOWN TEXT INSIDE CHAT AREA */
div[data-testid="stChatMessageContent"] p,
div[data-testid="stChatMessageContent"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "documents" not in st.session_state:
    st.session_state.documents = []    

if "filename" not in st.session_state:
    st.session_state.filename = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_ready" not in st.session_state:
    st.session_state.document_ready = False

# =====================================================
# LOAD EMBEDDING MODEL
# =====================================================

@st.cache_resource
def load_rag_engine():
    return RAGEngine()

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>📚 NEXUS NOTEWISE AI</h1>
    <h3>Intelligent Document Research Assistant</h3>
    <p>Upload your notes. Ask anything. Discover answers
    with AI-powered semantic search and source references.</p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.title("🧠 NOTEWISE AI")
    st.caption("Your personal AI study companion")
    st.divider()

    st.subheader("📂 Document Manager")

    uploaded_file = st.file_uploader(
        "Upload your study PDF",
        type=["pdf"]
    )

    process_button = st.button(
        "⚡ Process Document",
        use_container_width=True
    )

    st.divider()

    st.subheader("📊 Document Status")

    if st.session_state.document_ready:
        st.success("Document processed")
        st.write("📄", st.session_state.filename)
        st.write("🧩 Total chunks:", len(st.session_state.chunks))
    else:
        st.info("No document loaded yet")

    if st.button("🗑️ Clear Document", use_container_width=True):
        st.session_state.chunks = []
        st.session_state.documents = []
        st.session_state.filename = ""
        st.session_state.chat_history = []
        st.session_state.document_ready = False
        st.rerun()

# =====================================================
# PROCESS PDF
# =====================================================

if process_button:

    if uploaded_file is None:
        st.warning("Please upload a PDF first.")

    else:
        temp_path = None

        try:
            with st.spinner("📖 Extracting PDF content..."):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                processor = PDFProcessor(temp_path)
                documents = processor.extract_text()

                if not documents:
                    st.error(
                        "No selectable text found. "
                        "Please upload a text-based PDF."
                    )
                else:
                    chunks = processor.create_chunks(
                        documents,
                        chunk_size=500,
                        overlap=100
                    )

                    if not chunks:
                        st.error("No text chunks could be created.")
                    else:
                        with st.spinner(
                            "🧠 Generating document embeddings..."
                        ):
                            engine = load_rag_engine()
                            engine.create_embeddings(chunks)

                        st.session_state.chunks = chunks
                        st.session_state.documents = documents
                        st.session_state.filename = uploaded_file.name
                        st.session_state.document_ready = True
                        st.session_state.chat_history = []

                        st.success(
                            f"Successfully processed "
                            f"{uploaded_file.name}!"
                        )

        except Exception as error:
            st.error(f"Document processing failed: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

# =====================================================
# MAIN CHAT INTERFACE
# =====================================================

# =====================================================
# RETRIEVAL EVALUATION QUESTIONS
# =====================================================

EVALUATION_QUESTIONS = [
    "What is the main topic of this document?",
    "What are the important concepts explained?",
    "What are the key characteristics discussed?",
    "What are the advantages mentioned?",
    "What are the disadvantages or limitations?",
    "What are the applications described?",
    "What are the different types or categories explained?",
    "What is the working process described?",
    "What examples are provided in the document?",
    "What is the conclusion of this document?"
]

st.subheader("💬 Chat with Your Notes")

if not st.session_state.document_ready:

    st.info(
        "👈 Upload a PDF in the sidebar and click "
        "'Process Document' to get started."
    )

    st.markdown("""
    ### ✨ What can NOTEWISE AI do?

    - 🔍 Find relevant information in your notes.
    - 🤖 Generate answers using Gemini AI.
    - 📑 Display source page references.
    - 🧠 Understand questions through semantic search.
    - 📚 Help you study more efficiently.
    """)

else:

    # Display previous conversations
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask a question about your document..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                with st.spinner("🔎 Searching your notes..."):

                    engine = load_rag_engine()

                    if (
                        engine.embeddings is None
                        or engine.chunks != st.session_state.chunks
                    ):
                        engine.create_embeddings(
                            st.session_state.chunks
                        )

                    retrieved = engine.retrieve(
                        question,
                        top_k=3
                    )

                if not retrieved or retrieved[0]["similarity"] < 0.25:

                    answer = (
                        "I could not find this in the document. "
                        "Please ask a question related to the uploaded notes."
                    )

                elif not API_KEY:

                    answer = (
                        "Gemini API key is missing. "
                        "Please configure GEMINI_API_KEY in your .env file."
                    )

                else:

                    context = "\n\n".join([
                        f"Page {item['page']}:\n{item['text']}"
                        for item in retrieved
                    ])

                    prompt = f"""
You are NEXUS NOTEWISE AI, a study assistant.

Answer the user's question using ONLY the provided document passages.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the passages do not contain enough evidence,
   reply exactly: I could not find this in the document.
4. Give a clear and student-friendly answer.
5. Do not invent page numbers.

DOCUMENT PASSAGES:
{context}

USER QUESTION:
{question}

ANSWER:
"""

                    client = genai.Client(api_key=API_KEY)

                    with st.spinner("🤖 Generating your answer..."):

                        response = client.models.generate_content(
                            model=GEMINI_MODEL,
                            contents=prompt
                        )

                        answer = (
                            response.text.strip()
                            if response.text
                            else "I could not generate an answer."
                        )

                st.markdown(answer)

                if retrieved:
                    pages = sorted(set(
                        item["page"] for item in retrieved
                    ))

                    st.markdown("### 📚 Source References")

                    for item in retrieved:
                        st.markdown(
                            f"""
                            <div class="source-card">
                                <b>📄 Page {item['page']}</b>
                                <br>
                                <small>
                                Similarity: {item['similarity']:.4f}
                                </small>
                                <br><br>
                                {item['text'][:500]}...
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    st.caption(
                        "Retrieved source pages: "
                        + ", ".join(map(str, pages))
                    )

            except Exception as error:
                answer = f"Something went wrong: {error}"
                st.error(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

# =====================================================
# FOOTER
# =====================================================

# =====================================================
# RETRIEVAL EVALUATION DASHBOARD
# =====================================================

st.divider()

st.subheader("📊 Document Retrieval Evaluation")

st.write(
    "Evaluate semantic search performance using "
    "10 questions and compare different chunk sizes."
)

if st.session_state.document_ready:

    if st.button(
        "🚀 Run Retrieval Evaluation",
        use_container_width=True
    ):

        try:

            engine = load_rag_engine()

            with st.spinner(
                "🧠 Comparing chunk sizes and evaluating retrieval..."
            ):

                # Compare 300-word and 500-word chunks
                comparison_df = compare_chunk_sizes(
                    st.session_state.documents,
                    engine,
                    EVALUATION_QUESTIONS,
                    chunk_sizes=(300, 500)
                )

                # Restore original application embeddings
                engine.create_embeddings(
                    st.session_state.chunks
                )

                # Evaluate all 10 questions
                evaluator = RetrievalEvaluator(engine)

                evaluation_df = evaluator.evaluate(
                    EVALUATION_QUESTIONS,
                    top_k=3
                )

            st.success("Retrieval evaluation completed!")

            # CHUNK COMPARISON
            st.markdown("### 📏 Chunk Size Comparison")

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            # RETRIEVAL RESULTS
            st.markdown("### 🔍 Question-wise Retrieval Results")

            st.dataframe(
                evaluation_df,
                use_container_width=True,
                hide_index=True
            )

            # SUMMARY METRICS
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Questions Tested",
                    len(EVALUATION_QUESTIONS)
                )

            with col2:
                st.metric(
                    "Total Retrieved Passages",
                    len(evaluation_df)
                )

            with col3:
                avg_score = (
                    evaluation_df["Similarity Score"].mean()
                    if not evaluation_df.empty
                    else 0
                )

                st.metric(
                    "Average Similarity",
                    f"{avg_score:.4f}"
                )

            # DOWNLOAD RESULTS
            st.download_button(
                "📥 Download Evaluation Results",
                data=evaluation_df.to_csv(index=False),
                file_name="nexus_retrieval_evaluation.csv",
                mime="text/csv",
                use_container_width=True
            )

            st.download_button(
                "📥 Download Chunk Comparison",
                data=comparison_df.to_csv(index=False),
                file_name="nexus_chunk_comparison.csv",
                mime="text/csv",
                use_container_width=True
            )

        except Exception as error:

            st.error(
                f"Evaluation failed: {error}"
            )

else:

    st.info(
        "👈 Upload and process a PDF to unlock Retrieval Evaluation."
    )

st.divider()

st.markdown(
    "<center>✨ NEXUS NOTEWISE AI | "
    "Powered by RAG, Sentence Transformers & Gemini</center>",
    unsafe_allow_html=True
)