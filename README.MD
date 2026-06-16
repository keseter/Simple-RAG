## Ollama PDF RAG Project

This project is a beginner-friendly Retrieval-Augmented Generation (RAG) app built with Ollama, LangChain, Chroma, and Python.

The main idea is simple:

1. Load a PDF from the `data/` folder.
2. Break the PDF into smaller text chunks.
3. Turn those chunks into embeddings.
4. Store the embeddings in a vector database.
5. Retrieve the most relevant chunks when a user asks a question.
6. Ask the model to answer using only the retrieved PDF context.

## What This Codebase Does

This repo helps us ask questions about a PDF document instead of asking the model to answer from general knowledge alone.

That is what makes it RAG:

- `Retrieval` means we first search the PDF for the most relevant text.
- `Augmented` means we pass that retrieved text into the prompt.
- `Generation` means the model writes the final answer.

In this project, the PDF file is:

```text
./data/BOI.pdf
```

The chat model is:

```text
llama3.2
```

The embedding model is:

```text
nomic-embed-text
```

## RAG Flow in This Project

The pipeline works like this:

```text
PDF -> Loader -> Text Chunks -> Embeddings -> Chroma Vector DB
   -> Retriever -> Prompt -> Ollama LLM -> Final Answer
```

More specifically:

1. `UnstructuredPDFLoader` reads the PDF.
2. `RecursiveCharacterTextSplitter` breaks the PDF into overlapping chunks.
3. `OllamaEmbeddings` converts chunks into vectors.
4. `Chroma` stores those vectors for similarity search.
5. `MultiQueryRetriever` creates multiple versions of the user question.
6. The retriever finds the best matching chunks.
7. `ChatOllama` answers using the retrieved context only.

## Why MultiQueryRetriever Is Used

Instead of searching the vector database with only one version of the question, this project asks the LLM to generate several alternate versions of the same question.

That helps retrieval because different phrasings can match different useful chunks from the PDF.

Example:

```text
User question: How do I report BOI?

The retriever may also search for:
- How is BOI filed?
- What are the BOI reporting steps?
- How do business owners submit BOI information?
```

This usually improves the quality of the retrieved context.

## Project Files

`pdf-rag.py`

Terminal version of the RAG workflow. It loads the PDF, creates chunks, builds the vector database, retrieves context, and prints the answer in the console.

`pdf-rag-clean.py`

A cleaner version of the same RAG flow with functions separated more clearly.

`pdf-rag-streamlit.py`

Streamlit app version of the project. It provides a text box so a user can type a question and get an answer in the browser.

`start1.py`

Simple Ollama API example for testing model responses from Python.

`Modelfile`

Ollama model configuration file if you are creating a custom Ollama model.

`requirements.txt`

Python dependencies used by the project.

`data/`

Stores local project data such as the PDF files used for RAG.

## Setup

Create and activate the virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
pip install streamlit
```

Make sure Ollama is installed and running locally.

Pull the models used by the project if needed:

```powershell
ollama pull llama3.2
ollama pull nomic-embed-text
```

## Run the Terminal Version

```powershell
python pdf-rag.py
```

## Run the Streamlit Version

```powershell
python -m streamlit run pdf-rag-streamlit.py
```

## Notes

- The code currently uses LangChain packages split across `langchain_core`, `langchain_community`, and `langchain_classic`.
- Some older tutorials use imports like `langchain.prompts` or `langchain.retrievers`, but newer versions moved those modules.
- If you see import errors, check that the package is installed in `.venv` and that you are running the script from the same environment.

## Summary

This codebase is a local PDF question-answering system powered by Ollama.

It reads a PDF, stores searchable embeddings, retrieves relevant sections, and uses those sections to answer questions more accurately than a normal model-only prompt.



Brainstorming:
![alt text](image.png)


RAG Modif:
![alt text](image-1.png)


For this line of code:
# a simple technique to generate multiple questions from a single question and then retrieve documents
# based on those questions, getting the best of both worlds.
QUERY_PROMPT = PromptTemplate(
    input_variables=["question"],
    template="""You are an AI language model assistant. Your task is to generate five
    different versions of the given user question to retrieve relevant documents from
    a vector database. By generating multiple perspectives on the user question, your
    goal is to help the user overcome some of the limitations of the distance-based
    similarity search. Provide these alternative questions separated by newlines.
    Original question: {question}""",
)

Normal Retrieval

Without MultiQueryRetriever:

User Question
     ↓
Embedding
     ↓
Vector Search
     ↓
Top 3 Chunks

Only one search is performed.

MultiQuery Retrieval

Instead:

User Question
     ↓
LLM
     ↓
5 Alternative Questions
     ↓
5 Searches
     ↓
Combine Results
     ↓
Best Chunks

This often improves retrieval quality.
![alt text](image-2.png)

![alt text](image-3.png)



