 Planning

    Goal

The goal of this project is to build a Retrieval-Augmented Generation (RAG) application that answers questions about professor reviews using semantic search.

        Initial Plan

 Collect professor review documents.
 Store the reviews as text files.
 Generate embeddings using sentence-transformers.
 Store embeddings in ChromaDB.
Create a Gradio interface for user questions.
 Display source documents with each response.

       Document Collection

Ten review documents about Professor Smith were created and stored in the documents folder.

      Chunking Strategy

Each review was treated as one chunk because the reviews are short and self-contained. No overlap was used.

       Embedding Model

The project uses the all-MiniLM-L6-v2 model from sentence-transformers.

      Vector Database

ChromaDB was used to store embeddings and perform semantic retrieval.

     Query Interface

A Gradio interface was implemented with a text input and text output.

     Updates After Implementation

The original plan was successfully completed. Semantic search was implemented with ChromaDB and source attribution was added to every response.

One limitation observed during evaluation is that semantic search still returns related reviews when the answer does not exist in the documents. This behavior was documented as an honest failure case.
