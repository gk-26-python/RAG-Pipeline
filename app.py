from pathlib import Path

from embedding import EmbeddingPipeline
from search import RAGSearch
from src.data_loader import load_all_documents
from vectorstore import FaissVectorStore

if __name__ == "__main__":
    data_dir = Path(__file__).resolve().parent / ".venv" / "data" / "pdf"
    # documents = load_all_documents(str(data_dir))
    # print(f"Loaded {len(documents)} documents.")
    
    # # Initialize the embedding pipeline
    # embedding_pipeline = EmbeddingPipeline()
    
    # # Chunk the documents
    # chunks = embedding_pipeline.chunk_documents(documents)
    
    # Generate embeddings for the chunks
    # chunkvectors= embedding_pipeline.embed_chunks(chunks)
    # print(f"Generated embeddings for {len(chunkvectors)} chunks.")

    store = FaissVectorStore("faiss_store")
    # build the vector store from the loaded documents initially first time we can call
   # store.build_from_documents(documents)
    store.load()  # Load the existing vector store from disk
    # print(store.query("what is leave policy", top_k=3))
    rag_search = RAGSearch()
    query = "What are the effects on the benefits I receive if my probation is extended?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)
