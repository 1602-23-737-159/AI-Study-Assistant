import faiss
import numpy as np
import os
import pickle


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension

        self.data_folder = os.path.join(
            os.path.dirname(__file__),
            "vector_data"
        )

        os.makedirs(self.data_folder, exist_ok=True)

        self.index_path = os.path.join(
            self.data_folder,
            "faiss_index.bin"
        )

        self.chunks_path = os.path.join(
            self.data_folder,
            "chunks.pkl"
        )

        self.chunks = []

        self.load()

    def add_embeddings(self, chunks, embeddings):

        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count must match")

        if not chunks:
            return

        vectors = np.asarray(embeddings, dtype="float32")

        self.index.add(vectors)
        self.chunks.extend(chunks)

        self.save()

    def search(self, query_embedding, top_k=3):

        if self.index.ntotal == 0:
            return []

        query_vector = np.asarray(
            [query_embedding],
            dtype="float32"
        )

        distances, indices = self.index.search(
            query_vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for distance, index in zip(distances[0], indices[0]):

            if index == -1:
                continue

            results.append({
                "chunk": self.chunks[index]["text"],
                "page": self.chunks[index]["page"],
                "distance": float(distance)
            })

        return results

    def save(self):

        faiss.write_index(self.index, self.index_path)

        with open(self.chunks_path, "wb") as file:
            pickle.dump(self.chunks, file)

        print("Vector database saved successfully!")

    def load(self):

        if (
            os.path.exists(self.index_path)
            and os.path.exists(self.chunks_path)
        ):

            self.index = faiss.read_index(self.index_path)

            with open(self.chunks_path, "rb") as file:
                self.chunks = pickle.load(file)

            print("Previous vector database loaded successfully!")

        else:

            self.index = faiss.IndexFlatL2(self.dimension)

            print("Starting with an empty vector database.")

    def clear(self):

        self.index = faiss.IndexFlatL2(self.dimension)
        self.chunks = []

        if os.path.exists(self.index_path):
            os.remove(self.index_path)

        if os.path.exists(self.chunks_path):
            os.remove(self.chunks_path)

        print("Previous vector database cleared successfully!")
