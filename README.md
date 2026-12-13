📚 NEXUS NOTEWISE AI

🌐 Live Demo: "NEXUS NOTEWISE AI" (https://nexus-notewise-ai-puhh7frpijcka6d6ls9xo3.streamlit.app/)

Intelligent Document Research Assistant | RAG-Based AI Application

NEXUS NOTEWISE AI is an AI-powered document research assistant that allows users to upload PDF study materials, ask natural-language questions, and receive context-aware answers with relevant source page references.

Built using Retrieval-Augmented Generation (RAG), Sentence Transformers, semantic search, and Google's Gemini API, the application transforms static study documents into interactive knowledge sources.

---

✨ Key Features

- 📄 PDF Document Processing – Upload and extract text from PDF documents.
- 🧩 Intelligent Text Chunking – Divide documents into manageable chunks while preserving page references.
- 🧠 Semantic Embeddings – Generate vector embeddings using Sentence Transformers.
- 🔍 Semantic Search – Retrieve relevant passages based on question meaning.
- 🤖 AI-Powered Answers – Generate student-friendly responses using Google Gemini.
- 📚 Source References – Display relevant document pages and similarity scores.
- 📊 Retrieval Evaluation – Evaluate retrieval using 10 test questions.
- 📏 Chunk Size Comparison – Compare retrieval performance with 300-word and 500-word chunks.
- 📥 CSV Export – Download evaluation results and comparison reports.

---

🛠️ Technology Stack

Technology| Purpose
Python| Core programming
Streamlit| Interactive web interface
PyMuPDF| PDF text extraction
Sentence Transformers| Text embeddings
NumPy| Vector similarity calculations
Pandas| Evaluation and data analysis
Google Gemini API| AI answer generation
python-dotenv| Environment variable management

---

🏗️ Project Architecture

1. Document Upload – User uploads a PDF.
2. Text Extraction – PyMuPDF extracts page-wise document content.
3. Text Chunking – Extracted text is divided into overlapping chunks.
4. Embedding Generation – Sentence Transformers converts chunks into numerical vectors.
5. Semantic Retrieval – Relevant passages are retrieved using cosine similarity.
6. Answer Generation – Gemini generates answers using retrieved document context.
7. Source Attribution – Relevant page numbers are displayed.
8. Retrieval Evaluation – Ten questions are tested, and different chunk sizes are compared.

---

📁 Project Structure

NEXUS-NOTEWISE-AI/
│
├── app.py
├── rag_engine.py
├── pdf_processor.py
├── evaluation.py
├── requirements.txt
├── README.md
├── sample_notes.pdf
├── .gitignore
│
└── .env  (private - not uploaded)

---

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/Rithika04-create/NEXUS-NOTEWISE-AI.git
cd NEXUS-NOTEWISE-AI

2. Create a virtual environment

python -m venv venv

3. Activate the environment

Windows:

venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

5. Configure Gemini API

Create a ".env" file in the project root:

GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_supported_gemini_model

Keep your API key private. Never upload ".env" to GitHub.

6. Run the application

python -m streamlit run app.py

Open the local URL displayed in your terminal.

---

📊 Retrieval Evaluation

The evaluation module tests semantic retrieval using ten questions and compares two chunk configurations.

Parameter| Configuration
Test Questions| 10
Chunk Size 1| 300 words
Chunk Size 2| 500 words
Chunk Overlap| 100 words
Retrieved Passages| Top 3
Evaluation Output| CSV

The evaluation dashboard reports retrieval counts and average similarity scores. These metrics measure retrieval behavior, not independently verified answer correctness.

---

🎯 Project Objectives

- Demonstrate practical implementation of Retrieval-Augmented Generation.
- Explore semantic search and vector embeddings.
- Improve document-based question answering.
- Evaluate retrieval behavior using different chunk sizes.
- Provide transparent answers with source page references.

---

🔮 Future Enhancements

- Multi-document knowledge retrieval.
- Conversational memory.
- Advanced retrieval evaluation metrics.
- Hybrid search using keyword and semantic retrieval.
- Deployment with cloud-based hosting.

---

👩‍💻 Developer

Rithika S

AI & ML | Computer Science and Engineering

Project: NEXUS NOTEWISE AI

---

⭐ Turning static study notes into intelligent, searchable knowledge with Generative AI and RAG.
