# Knowledge Management System (RAG)

## **Description**

This **Intelligent Knowledge Management System** uses **RAG (Retrieval-Augmented Generation)** to provide context-aware answers based on uploaded documents. Users can upload PDFs, DOCX, or TXT files, perform **semantic search**, and get precise responses using **LangChain, ChromaDB/Pinecone, LangSmith, and Hugging Face embeddings**.

---

## **Features**

* Upload documents (PDF, DOCX, TXT)
* Semantic search using embeddings
* Context-aware question answering (RAG)
* Demo local interface for testing
* Logs user queries and answers for analysis

---

## **Technologies Used**

| Category        | Technology/FW       | Purpose                                               |
| --------------- | ------------------- | ----------------------------------------------------- |
| Backend         | Python              | Core processing and pipeline                          |
| Embeddings      | Hugging Face        | Convert documents into semantic vectors               |
| Vector Database | ChromaDB / Pinecone | Store and retrieve vector embeddings                  |
| RAG Pipeline    | LangChain           | Context-aware retrieval and generation of answers     |
| Observability   | LangSmith           | Monitor queries and track performance                 |
| Frontend / Demo | Streamlit           | Interactive interface for document upload and queries |

---

## **Project Structure**

```
knowledge-management/
├─ app/
│  ├─ __init__.py
│  ├─ main.py             # Demo local interface
│  ├─ loader.py           # Upload and document parsing
│  ├─ embeddings.py       # Embedding generation
│  ├─ vectorstore.py      # Vector storage & retrieval
│  ├─ rag_pipeline.py     # RAG pipeline setup
│  └─ utils.py            # Helper functions
├─ data/
│  └─ documents/          # Sample documents
├─ reports/
│  └─ logs.csv            # Query logs
├─ requirements.txt       # Python dependencies
├─ README.md
└─ .gitignore
```

---

## **Installation**

### **1. Clone the repository**

```bash
git clone https://github.com/yourusername/knowledge-management.git
cd knowledge-management
```

### **2. Install dependencies**

```bash
pip install -r requirements.txt
```

### **3. Run the demo locally**

```bash
streamlit run app/main.py
```

Access the interface at [http://localhost:8501](http://localhost:8501)

---

## **Usage**

1. Upload documents (PDF, DOCX, TXT) in the demo interface.
2. Documents are split into chunks and embeddings are generated.
3. Embedded vectors are stored in **ChromaDB or Pinecone**.
4. Enter a question in the input box.
5. RAG pipeline retrieves relevant chunks and generates a response.
6. Response is displayed on the interface and logged in `reports/logs.csv`.

---

## **How It Works**

1. **Document Loader (`loader.py`)**

   * Reads documents, extracts text, and splits into chunks.

2. **Embeddings (`embeddings.py`)**

   * Converts each text chunk into a semantic vector using Hugging Face.

3. **Vector Store (`vectorstore.py`)**

   * Saves vectors in ChromaDB or Pinecone.
   * Performs similarity search for query matching.

4. **RAG Pipeline (`rag_pipeline.py`)**

   * Retrieves relevant vectors and generates responses using LLM.

5. **Interface (`main.py`)**

   * Streamlit-based interface for document upload and querying.

6. **Utilities (`utils.py`)**

   * Logs queries and responses for auditing and analysis.

---

## **Dataset / Document Format**

* Any PDF, DOCX, or TXT file containing text content.
* Example:

```
Title: Product Manual
Content: Instructions, features, and specifications.
```

---

## **Future Improvements**

* Add **multi-user support** with authentication.
* Integrate **email/Slack notifications** for important queries.
* Support **larger document sets** and batch processing.
* Improve **query context** handling and response summarization.
* Deploy as **cloud service** with API endpoints.

---

## **License**

MIT License

---
