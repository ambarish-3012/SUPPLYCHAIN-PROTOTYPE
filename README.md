
# AI Supply Chain Risk Manager — **Prototype (CSV/JSON + Streamlit + RAG)**

> **Goal:** Deliver early, actionable insight on supply-chain disruptions and their impact on shipments — like “Google Maps for supply chains” (detect → assess → explain).  
> This repository is the **Prototype** version. It validates the concept using **CSV/JSON data**, **OpenAI classification**, **RAG (Chroma)**, and **Streamlit UI**.

![Architecture](docs/architecture_prototype.png)

---

## 🧭 What’s in this Prototype
- ✅ Events ingested from **JSON**  
- ✅ Shipments from **CSV**  
- ✅ **OpenAI classifier**: predicts disruption type, severity, city, confidence  
- ✅ **Risk scoring**: simple formula for per-shipment impact  
- ✅ **RAG (Chroma)**: pulls evidence snippets from seeded `.txt` docs  
- ✅ **Streamlit UI**: integrates all steps into one interface  

⚠️ **Limitations (by design):**
- No persistence (alerts are ephemeral, only in memory)  
- No API layer (UI drives pipeline directly)  
- Mock data only (CSV/JSON)

This prototype proves the **idea is viable** — before moving to persistence + APIs (the MVP).

---

## 🧱 Tech Stack
- **UI:** Streamlit  
- **AI:** OpenAI Chat Completions (classification + explanations)  
- **RAG:** Chroma vector store + OpenAI embeddings  
- **Data:** CSV (shipments), JSON (events)  
- **Packaging:** Conda or venv, `.env` for secrets  

---

## 📁 Folder Structure
```
SUPPLYCHAIN-PROTOTYPE/
├── rag/
│   ├── load_docs.py      # build chroma_db from data/docs/*.txt
│   └── retriever.py      # semantic retrieval
├── tools/
│   └── score_risk.py     # transparent risk formula
├── data/
│   ├── shipments.csv     # sample shipments
│   ├── events.json       # sample events
│   └── docs/             # domain knowledge for RAG
├── app.py                # Streamlit UI (pipeline in one place)
├── requirements.txt
├── .env.example
└── docs/
    └── architecture_prototype.png
```

---

## 🛠️ Setup (Windows-friendly)

### 0) Prerequisites
- Python 3.10 (Conda recommended)  
- OpenAI API key  

### 1) Create environment & install deps
```bash
conda create -n supplychain-prototype python=3.10 -y
conda activate supplychain-prototype
pip install -r requirements.txt
```

### 2) Configure secrets
Copy `.env.example` → `.env` and fill:
```ini
OPENAI_API_KEY=sk-xxxxxxxx
```

### 3) Build the vector store (RAG)
```bash
python rag/load_docs.py
```
This creates `chroma_db/` locally. Add more `.txt` files to `data/docs/` any time and re-run this command.

### 4) Run the UI
```bash
streamlit run app.py
```
Now open http://localhost:8501 to see the end-to-end flow.

---

## 🔌 Flow (no API layer)
- **Event** (JSON) → **Classify** (OpenAI)  
- **Retrieve evidence** (Chroma RAG)  
- **Score shipments** (from CSV)  
- **Explain alert** (LLM output)  
- **Show in Streamlit** (ephemeral, no persistence)  

---

## 🧮 Risk Scoring (transparent)
```
risk_score = severity × value_weight × time_weight

value_weight:
  <= ₹200k → 0.7
  ₹200k–₹400k → 1.0
  > ₹400k → 1.3

time_weight (days to ETA):
  <= 5 → 1.5
  <= 14 → 1.2
  > 14 → 0.8
```

---

## 🧠 RAG (Retrieval Augmented Generation)
- Embeddings: OpenAI  
- Vector store: **Chroma** (local on-disk)  
- Add domain knowledge as `.txt` files under `data/docs/` then run `python rag/load_docs.py`  
- Retrieval is semantic; the alert includes evidence snippets for explainability.

---

## 🧩 Troubleshooting
- **OpenAI auth error** → verify `OPENAI_API_KEY`; internet access required.  
- **Chroma warnings** → safe to ignore; we’ll migrate to `langchain-chroma` later.  
- **Unicode / Windows path issues** → run in a simple folder (no special chars); use Conda env.

---

## 🗺️ Roadmap (Prototype → MVP)
- Replace CSV/JSON with persistent DB (MySQL/Postgres)  
- Add API layer (FastAPI)  
- Persist alerts and shipment impacts  
- Notifications (Email/Slack)  
- Multi-event ingestion (RSS)  

---

## 🆚 Prototype vs MVP — what changed
| Area | Prototype | MVP |
|---|---|---|
| Data | **CSV/JSON** | MySQL (persistent) |
| API | None | **FastAPI** endpoints |
| Alerts | Ephemeral | **Stored with impacts** |
| UI | Calls local functions | **Calls API** |
| RAG | Chroma local | Chroma local (expandable) |

---

## 🧭 How to publish to GitHub
```bash
# inside SUPPLYCHAIN-PROTOTYPE folder
git init
git add .
git commit -m "feat: Prototype (Streamlit + OpenAI + RAG + CSV/JSON)"
git branch -M main
git remote add origin https://github.com/<your-user>/SUPPLYCHAIN-PROTOTYPE.git
git push -u origin main
```

---

## 📜 License


---

## 🙌 Credits
- Ambarish Chakraborty — product idea, prototype execution  
- OpenAI, Streamlit, LangChain/Chroma community
