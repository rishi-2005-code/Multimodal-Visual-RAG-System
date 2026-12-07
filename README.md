# Multimodal Visual RAG System

An end-to-end Multimodal Retrieval-Augmented Generation (RAG) system built with **LangChain**, **Pinecone**, **Groq**, and **PyMuPDF**. This project demonstrates how to extract, index, and query multi-modal documents containing both textual content and complex visual information (charts, tables, diagrams, and financial reports).

---

## 📌 Overview

Traditional RAG pipelines struggle when documents contain critical information embedded in images, charts, and structured layouts. This project addresses that challenge by implementing a visual and textual multimodal pipeline:

1. **Document Ingestion & Parsing**: Extract both text, tables, and visual page components from complex PDFs using `PyMuPDF` (`fitz`).
2. **Multimodal Embeddings**: Generate vector embeddings for text and visual content with Hugging Face sentence transformers.
3. **Vector Storage**: Index representations into **Pinecone** for fast, high-dimensional similarity search.
4. **Context-Aware Generation**: Retrieve relevant chunks and generate synthesized responses with high-speed LLMs via **Groq**.

---

## 📂 Repository Contents

| File | Description |
| :--- | :--- |
| [`Build_Multimodal_RAG_NovaCore.ipynb`](./Build_Multimodal_RAG_NovaCore.ipynb) | End-to-end interactive notebook detailing the multimodal RAG pipeline implementation |
| [`NovaCore_Multimodal_Company_Report_2026.pdf`](./NovaCore_Multimodal_Company_Report_2026.pdf) | Sample multimodal corporate report used as the dataset |
| [`Multimodal_RAG_LangChain_Pinecone_With_Examples.pptx.pdf`](./Multimodal_RAG_LangChain_Pinecone_With_Examples.pptx.pdf) | Architectural slides and conceptual overview of the system |
| [`requirements.txt`](./requirements.txt) | Python dependencies required to run the pipeline |

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10+
- An API key from [Groq Console](https://console.groq.com/)
- An API key from [Pinecone](https://www.pinecone.io/)

### 2. Installation

Clone this repository and install the dependencies:

```bash
git clone https://github.com/Aarshpatel12/Multimodal-Visual-RAG-System-.git
cd Multimodal-Visual-RAG-System-
pip install -r requirements.txt
```

### 3. Environment Setup

Configure your API keys as environment variables:

```bash
export GROQ_API_KEY="your-groq-api-key"
export PINECONE_API_KEY="your-pinecone-api-key"
```

*(On Windows PowerShell: `$env:GROQ_API_KEY="your-groq-api-key"`, `$env:PINECONE_API_KEY="your-pinecone-api-key"`)*

### 4. Running the Notebook

Launch JupyterLab or VS Code / Google Colab:

```bash
jupyter notebook Build_Multimodal_RAG_NovaCore.ipynb
```

Follow the numbered sections in the notebook to parse the sample `NovaCore_Multimodal_Company_Report_2026.pdf`, generate embeddings, create your Pinecone index, and run multimodal visual queries.

### Safe index reuse

The notebook now uses report-content namespaces and stable document IDs instead of clearing the shared namespace. Exact reruns with the same ordered extracted documents upsert the same IDs; changed extraction output may leave old vectors in that report namespace, so use a new namespace or explicitly manage obsolete vectors if extraction changes. Existing incompatible indexes are rejected; readiness polling is bounded. Run offline helper tests with `python -m unittest discover -s tests -v`. Modified notebook cells have their stale outputs cleared; other historical outputs are retained and are not evidence of a new execution.
