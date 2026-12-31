
from flask import Flask, jsonify, request, send_from_directory
from pdf_processor import extract_pages_from_pdf, split_pages_into_chunks
from embedding_processor import generate_embeddings
from vector_store import VectorStore
from llm_processor import generate_answer

import os

# Frontend folder path
FRONTEND_FOLDER = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "frontend")
)

# Create Flask application
app = Flask(
    __name__,
    static_folder=FRONTEND_FOLDER,
    static_url_path=""
)

# Create FAISS vector database
vector_store = VectorStore(dimension=384)


# Home route - serve frontend
@app.route("/")
def home():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# Health check route
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


# Upload PDF route
@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Please upload a PDF file"}), 400

    try:
        # Extract text along with page numbers
        pages = extract_pages_from_pdf(file)

        if not pages:
            return jsonify({
                "error": "No readable text found in PDF"
            }), 400

        # Split pages into chunks
        chunks = split_pages_into_chunks(pages)

        if not chunks:
            return jsonify({
                "error": "Unable to create text chunks"
            }), 400

        # Generate embeddings from chunk text
        chunk_texts = [chunk["text"] for chunk in chunks]
        embeddings = generate_embeddings(chunk_texts)

        # Clear previous database
        vector_store.clear()

        # Store new chunks and embeddings
        vector_store.add_embeddings(chunks, embeddings)

        return jsonify({
            "message": "PDF uploaded and indexed successfully",
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": len(chunks),
            "embedding_count": len(embeddings),
            "embedding_dimensions": len(embeddings[0]),
            "stored_vectors": vector_store.index.ntotal
        })

    except Exception as e:
        print("PDF processing error:", e)
        return jsonify({
            "error": "Unable to process this PDF"
        }), 400


# Ask question route
@app.route("/ask", methods=["POST"])
def ask_question():

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please provide a question"
        }), 400

    if vector_store.index.ntotal == 0:
        return jsonify({
            "error": "Please upload a PDF first"
        }), 400

    try:
        # Generate question embedding
        question_embedding = generate_embeddings([question])

        # Retrieve relevant PDF chunks
        results = vector_store.search(
            question_embedding[0],
            top_k=3
        )

        # Prepare context for LLM
        context = "\n\n".join(
            result["chunk"] for result in results
        )

        # Generate answer
        answer = generate_answer(question, context)

        return jsonify({
            "question": question,
            "answer": answer,
            "retrieved_chunks": len(results),
            "sources": results
        })

    except Exception as e:
        print("Question processing error:", e)
        return jsonify({
            "error": "Unable to generate an answer"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
