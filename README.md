   The Unofficial Guide

         Domain and Document Sources

This project focuses on professor reviews. The documents consist of ten text files (review1.txt through review10.txt) containing student feedback about Professor Smith. These files were created manually and stored in the documents folder.

         Chunking Strategy and Reasoning

Each review file was treated as a single chunk. Since the reviews are short and self-contained, no overlap was used. This approach preserves the meaning of each review and avoids unnecessary fragmentation.

            Sample Chunks

Source: review2.txt

Professor Smith gives detailed feedback on assignments. Several students mention that office hours are very helpful.

Source: review4.txt

Students report that quizzes are short and closely follow examples shown during class.

Source: review5.txt

Students appreciate that Professor Smith answers emails quickly and provides useful comments on projects.

Source: review8.txt

Students recommend starting projects early because they take longer than expected.

Source: review10.txt

Reviewers mention that Professor Smith cares about student success and provides extra help when needed.

          Embedding Model

This project uses the sentence-transformers model all-MiniLM-L6-v2. The model provides good semantic search performance while remaining lightweight and fast.

For a production deployment, larger models could provide better accuracy, but they would require more memory and computation time.

      Retrieval Tests

Query 1

Query:

Does Professor Smith give useful feedback?

Top Retrieved Chunks:

 review10.txt
 review6.txt
 review5.txt

These chunks are relevant because they discuss helpful comments, student support, and feedback.

 Query 2

Query:

Are office hours helpful?

Top Retrieved Chunks:

review2.txt

This chunk is relevant because it explicitly mentions office hours.

  Query 3

Query:

Should students start projects early?

Top Retrieved Chunks:

review8.txt

This chunk is relevant because it recommends beginning projects early.

Grounded Generation

Grounding is enforced by retrieving information only from the stored review documents. The response is based on retrieved chunks, and source document names are displayed with each answer.

         Example Responses

Question:

Does Professor Smith give useful feedback?

Response:

Students appreciate useful comments on projects and extra help when needed.

Sources:

review5.txt
review10.txt

Question:

Are office hours helpful?

Response:

Students report that office hours are very helpful.

Sources:

 review2.txt

Out-of-Scope Query

Question:

What textbook does Professor Smith use?

Response:

No reliable information is available because none of the documents discuss textbooks.

Query Interface

Input:

Natural language question.

Output:

Retrieved information with source attribution.

Example:

Input:

Does Professor Smith give useful feedback?

Output:

Relevant reviews and source file names.

 Honest Failure Case

When asked about the attendance policy or textbook, the system still retrieves related reviews even though no document contains the requested information. This occurs because semantic search always returns the closest matches rather than explicitly refusing unsupported queries.

 Spec Reflection

The specification helped guide the design of the retrieval system and evaluation process.

Implementation differed from the specification because the documents were represented as one chunk each instead of using overlapping chunks. This choice was made because the reviews were short.

    AI usage

 AI assistance was used to generate the initial project structure and code examples.

 AI suggestions were revised and corrected during debugging, particularly for file organization, ChromaDB indexing, and query processing.
