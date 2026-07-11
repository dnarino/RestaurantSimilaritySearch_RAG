# Restaurant Vector Search CLI (lab_restaurant)

A fast, semantic search system for restaurant menus utilizing ChromaDB as a vector store, Pydantic for schema validation, and Hugging Face's Sentence Transformers for local embeddings. It features an interactive, tabulated color CLI terminal interface.

---

## 🛠️ Technology Stack

* **Language:** Python 3.13
* **Package Manager:** `uv` (modern, ultra-fast Python packaging)
* **Vector Database:** [ChromaDB](https://docs.trychroma.com/) (running as a local HTTP server)
* **Embedding Model:** `sentence-transformers/all-mpnet-base-v2` (768-dimensional local embeddings)
* **Schema Validation:** [Pydantic v2](https://docs.pydantic.dev/latest/)
* **CLI Layout & Formatting:** [Rich](https://rich.readthedocs.io/en/stable/)

---

## 📦 Project Architecture

```
/tests
├── main.py                     # Entry point & interactive CLI search loop
├── pyproject.toml              # Project dependencies and metadata
├── README.md                   # Project documentation
└── lab_restaurant              # Core restaurant package
    ├── config.py               # Dynamic path resolution and environment variables
    ├── database.py             # Singleton ChromaDB client connection manager
    ├── models.py               # Pydantic schemas (fault-tolerant nested definitions)
    ├── parser.py               # JSON dataset loader and validator
    ├── search.py               # Ingestion (upserts) and filtered vector query logic
    └── FoodDataSet.json        # Restaurant dataset containing menu items
```

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have [Docker](https://www.docker.com/) and [uv](https://github.com/astral-sh/uv) installed.

### 2. Start ChromaDB Server
ChromaDB runs inside a Docker container. Start the container on port `8000`:

```bash
docker run -d -p 8000:8000 --name chromadb_server chromadb/chroma
```

*(If the container is already created, you can simply run `docker start chromadb_server`).*

### 3. Run the Interactive CLI
Launch the application using `uv`. It will automatically resolve dependencies, download the embedding model, load the `FoodDataSet.json` dataset, and open the interactive query terminal:

```bash
uv run python main.py
```

---

## 🔍 Features

* **Resilient Data Validation:** Uses nested Pydantic models with optional defaults to handle incomplete JSON records seamlessly without crashing.
* **Singleton Client Lifecycle:** Prevents duplicate connections to ChromaDB.
* **Semantic Query Filtering:** Search items based on natural language queries, and filter them by **Cuisine Type** and **Maximum Calories** limit.
* **Polished CLI:** Displays rank, similarity score, cuisine, calories, and description snippets inside a clean, colorized grid table.
