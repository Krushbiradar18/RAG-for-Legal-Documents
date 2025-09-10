#!/usr/bin/env python3
"""
Legal Document RAG System

This script implements a Retrieval Augmented Generation (RAG) pipeline for legal documents.
It extracts text from PDFs, creates embeddings, stores them in a vector database,
and answers user queries using Google's Gemini LLM.

Requirements:
- PyPDF2
- llama-index
- sentence-transformers
- chromadb
- google-generativeai
"""

import os
import PyPDF2
import chromadb
import google.generativeai as genai
from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.node_parser import SentenceSplitter
from typing import List, Optional


# Set your Google API key - should be stored in environment variables in production
api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key or api_key == "your-api-key-here":
    print("No Google API key found in environment variables.")
    api_key = input("Please enter your Google Gemini API key: ")
    os.environ["GOOGLE_API_KEY"] = api_key

genai.configure(api_key=api_key)


def load_pdf(path: str) -> str:
    """
    Extract text from a PDF document.
    
    Args:
        path: Path to the PDF file
        
    Returns:
        Extracted text as a string
    """
    print(f"Loading PDF from {path}...")
    text = ""
    
    try:
        with open(path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Extract text from each page
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text()
                
        print(f"Successfully extracted {len(text)} characters from the PDF")
        return text
    
    except Exception as e:
        print(f"Error loading PDF: {e}")
        return ""


def create_index(text: str, persist_dir: Optional[str] = None) -> VectorStoreIndex:
    """
    Create a searchable index from the document text.
    
    Args:
        text: Text content extracted from the document
        persist_dir: Optional directory to persist the ChromaDB collection
        
    Returns:
        LlamaIndex VectorStoreIndex for querying
    """
    print("Creating document index...")
    
    # Configure LlamaIndex settings
    Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
    Settings.node_parser = SentenceSplitter(
        chunk_size=1024,
        chunk_overlap=200
    )
    
    # Create document
    document = Document(text=text)
    
    # Set up ChromaDB
    db_client = chromadb.PersistentClient(persist_dir) if persist_dir else chromadb.Client()
    
    # Try to get existing collection or create a new one
    collection_name = "legal_documents"
    try:
        # Try to get existing collection
        chroma_collection = db_client.get_collection(collection_name)
        print(f"Using existing collection: {collection_name}")
        # Clear existing data
        chroma_collection.delete(where={"source": {"$exists": True}}, where_document={"$contains": ""})
    except Exception:
        # Create new collection if it doesn't exist or other error occurs
        try:
            chroma_collection = db_client.create_collection(collection_name)
            print(f"Created new collection: {collection_name}")
        except Exception as e:
            # If there's an error creating the collection, try with a unique name
            import time
            unique_collection_name = f"{collection_name}_{int(time.time())}"
            print(f"Could not create or access collection '{collection_name}', creating '{unique_collection_name}' instead")
            chroma_collection = db_client.create_collection(unique_collection_name)
    
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    
    # Create and store the index
    index = VectorStoreIndex.from_documents(
        [document],
        vector_store=vector_store,
    )
    
    print("Index created successfully!")
    return index


def query_index(index: VectorStoreIndex, question: str) -> str:
    """
    Query the index with a user question and get a response using Gemini.
    
    Args:
        index: The document vector index
        question: User's question about the document
        
    Returns:
        Generated response from Gemini
    """
    print(f"Processing query: {question}")
    
    # Retrieve relevant text chunks from the index
    retriever = index.as_retriever(similarity_top_k=3)
    nodes = retriever.retrieve(question)
    
    # Extract the text from retrieved nodes
    retrieved_texts = [node.text for node in nodes]
    context = "\n\n".join(retrieved_texts)
    
    # Format prompt for Gemini
    prompt = f"""
    Use the following context to answer the question. If the answer is not in the context, 
    say that you don't know based on the provided information.
    
    CONTEXT:
    {context}
    
    QUESTION:
    {question}
    """
    
    # Generate response using Google Gemini
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content(prompt)
    
    return response.text


def main():
    """
    Main function to run the RAG pipeline interactively.
    """
    print("Legal Document RAG System")
    print("=" * 30)
    
    # Get PDF path from user or use default
    pdf_path = input("Enter path to PDF file (or press Enter to use sample): ").strip()
    if not pdf_path:
        pdf_path = "sample_legal_document.pdf"
        print(f"Using sample document: {pdf_path}")
    
    # Extract text from PDF
    document_text = load_pdf(pdf_path)
    if not document_text:
        print("Failed to extract text from the document. Exiting.")
        return
    
    # Create the document index
    index = create_index(document_text, persist_dir="./chroma_db")
    
    # Interactive query loop
    print("\nYou can now ask questions about the document.")
    print("Type 'exit' or 'quit' to end the program.\n")
    
    while True:
        question = input("\nYour question: ").strip()
        if question.lower() in ["exit", "quit"]:
            break
            
        if not question:
            continue
            
        try:
            answer = query_index(index, question)
            print("\nAnswer:")
            print("-" * 50)
            print(answer)
            print("-" * 50)
        except Exception as e:
            print(f"Error processing your question: {e}")
    
    print("Thank you for using the Legal Document RAG System!")


if __name__ == "__main__":
    main()
