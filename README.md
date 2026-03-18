# 🧠 NEWS-RAG: Intelligent News Retrieval & Q&A System

A **Retrieval-Augmented Generation (RAG)** based web application that crawls news data, builds a semantic search index, and answers user queries with context-aware responses.

---

## 🚀 Overview

This project implements a full **RAG pipeline** that:

* 🌐 Crawls news websites using Selenium
* 📄 Extracts and processes textual data
* 🔍 Converts data into embeddings
* 📦 Stores embeddings using FAISS
* 💬 Answers user queries using contextual retrieval + LLM

---

## 🏗️ Architecture

```
User Query
     ↓
Retriever (FAISS)
     ↓
Relevant Documents
     ↓
LLM (Generation)
     ↓
Final Answer
```

---

## ⚙️ Tech Stack

* **Python**
* **Selenium** – Web crawling
* **FAISS** – Vector database
* **Sentence Transformers** – Embeddings
* **FastAPI / Streamlit** – Web interface
* **PyTorch** – Model backend

---

## 📁 Project Structure

```
rag_web_project/
│
├── crawler.py                 # Crawls news data
├── selenium_crawler.py       # Handles dynamic pages
├── vectorize.py              # Converts text → embeddings
├── rag_pipeline.py           # Core RAG logic
├── query_retrieve.py         # Query handling
├── streamlit_app.py          # UI interface
│
├── models/                   # Saved models
├── vectorized_data.json      # Processed embeddings
├── crawled_pages.json        # Raw data
│
├── requirements.txt
└── .gitignore
```

---

## 🔧 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anakh1208/NEWS-RAG.git
cd NEWS-RAG
```

---

### 2. Create virtual environment

```bash
python -m venv rag_env
source rag_env/bin/activate   # Mac/Linux
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Step 1: Crawl Data

```bash
python crawler.py
```

---

### Step 2: Vectorize Data

```bash
python vectorize.py
```

---

### Step 3: Run RAG System

```bash
python rag_pipeline.py
```

---

### Step 4: Launch UI

```bash
streamlit run streamlit_app.py
```

---

## 💡 Features

* 🔎 Semantic search over news articles
* ⚡ Fast retrieval using FAISS
* 🧠 Context-aware answers
* 🌍 Handles dynamic websites (Selenium)
* 📊 Structured pipeline for scalability

---

## 📌 Use Cases

* News summarization
* Contextual Q&A
* Research assistance
* Information retrieval systems

---

## ⚠️ Important Notes

* `rag_env/` is excluded using `.gitignore`
* Large ML models are not pushed to GitHub
* Use `requirements.txt` to recreate environment

---

## 📈 Future Improvements

* Add source citations in answers
* Improve ranking (re-ranking models)
* Deploy on cloud (AWS / Render)
* Add multi-source crawling

---

## 👨‍💻 Author

**Anakhdeep K P**
BTech CSE | SRM Institute of Science and Technology

---

## ⭐ If you found this useful

Give this repo a star ⭐ and support the project!

---
