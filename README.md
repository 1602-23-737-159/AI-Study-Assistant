# AI Study Assistant

An AI-powered web application that allows students to upload PDF documents and ask questions about their content. It uses Retrieval-Augmented Generation (RAG) to provide relevant, context-based answers with source page references.

## Features

- Upload PDF documents through a web interface.
- Extract and split PDF text into smaller chunks.
- Generate semantic embeddings using Sentence Transformers.
- Retrieve relevant content using FAISS vector search.
- Generate context-aware answers using the Groq LLM API.
- Display source page references for answers.
- Preserve the vector index for use after restarting the backend.
- Reject questions when the uploaded document does not contain sufficient information.

## Tech Stack

- **Backend:** Python, Flask
- **AI / NLP:** Sentence Transformers, FAISS, Groq API
- **PDF Processing:** pypdf
- **Frontend:** HTML, CSS, JavaScript
- **Environment Management:** python-dotenv

## Project Structure

```text
AI-Study-Assistant/
│
├── backend/
│   ├── app.py
│   ├── pdf_processor.py
│   ├── embedding_processor.py
│   ├── vector_store.py
│   ├── llm_processor.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md
```

## How It Works

1. The user uploads a PDF document.
2. The backend extracts text from the PDF.
3. The extracted text is divided into smaller chunks.
4. Sentence Transformers converts the chunks into vector embeddings.
5. FAISS stores and searches the embeddings to retrieve relevant content.
6. The retrieved context and user question are sent to the Groq API.
7. The application generates an answer based on the document and displays relevant source pages.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Study-Assistant.git
cd AI-Study-Assistant


### 2. Create a virtual environment

python -m venv .venv


Activate it on Windows:

.venv\Scripts\Activate.ps1

### 3. Install dependencies

pip install -r backend/requirements.txt


### 4. Configure the API key

Create a `.env` file in the project root:

GROQ_API_KEY=your_groq_api_key


### 5. Run the application

python backend/app.py

Open your browser and visit:

http://127.0.0.1:5000

## Future Improvements

- Support multiple PDF documents.
- Add conversation history.
- Improve document retrieval and ranking.
- Deploy the application to a cloud platform.
- Add user authentication.

## Author

IT Student | Aspiring Software Engineer
## Application Screenshots

### Home Page
![AI Study Assistant Home Page](screenshots/home.png)

### PDF Upload and AI Question Answering
![PDF Upload and AI Answer](screenshots/question-answer.png)
