
from sentence_transformers import SentenceTransformer

# Load the embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

model = None


def get_model():
    global model

    if model is None:
        print("Loading embedding model...")
        model = SentenceTransformer(MODEL_NAME)
        print("Embedding model loaded successfully!")

    return model


def generate_embeddings(chunks):
    if not chunks:
        return []

    embedding_model = get_model()

    embeddings = embedding_model.encode(
        chunks,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings
