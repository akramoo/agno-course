# 🧠 Agno Agentic Programming Demos

This project demonstrates core agentic programming concepts using the [Agno framework](https://docs.agno.com), Google Gemini models, vector databases, and structured AI workflows.

---

## 📁 Project Structure

```
├── diagrams/                     # Mermaid or PNG diagrams
├── src/
│   ├── const/                    # Constants and shared values
│   │   └── values.py
│   ├── tools/                    # Constants and shared values
│   │   └── get\_hackernews\_stories.py
│   └── tools/                    # Agentic examples and scripts
│       ├── agents\_knowledge\_storage.py
│       ├── agents\_with\_structure\_output.py
│       ├── agents\_with\_tools\_setup.py
├── .env                         # API keys and configs
├── requirements.txt             # Python dependencies
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/agno-agentic-demos.git
cd agno-agentic-demos
```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your `.env`

Create a `.env` file in the project **root** (`tmp/.env`) with your keys:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

---

## 🚀 How to Run the Agent Examples

> Make sure your terminal is in the project root (where `requirements.txt` is).

### ▶️ Basic Agent + Tool + Structured Output

```bash
python src/tools/agents_with_tools_setup.py
```

### ▶️ Agent with Structured Output Model

```bash
python src/tools/agents_with_structure_output.py
```

### ▶️ Agent with Knowledge + LanceDB + Storage

```bash
python src/tools/agents_knowledge_storage.py
```

### ▶️ Get HackerNews Tech Headlines

```bash
python src/tools/get_hackernews_stories.py
```

---

## 📊 Diagrams

Find visual flow diagrams inside the `/diagrams` folder:

* `basic_llm_interaction.png`
* `basic_agent_interaction.png`
* `agno_with_structured_output.png`
* `agno_agent_with_knowledge_and_storage.png`

---

## 📚 Topics Covered

* Agent setup using [Agno](https://docs.agno.com)
* JSON mode vs Structured output
* Vector-based RAG with LanceDB
* SentenceTransformer embeddings
* Using Gemini models with tool integration
* Persistent memory via SQLite

---

## 🧩 Related Frameworks & Resources

| Framework     | Description                               | Docs / Link                                  |
| ------------- | ----------------------------------------- | -------------------------------------------- |
| 🧠 Agno       | Lightweight agentic programming framework | [Agno Docs](https://docs.agno.com)           |
| 🛠️ LangChain | Popular LLM orchestration framework       | [LangChain Docs](https://docs.langchain.com) |
| 🔁 LangGraph  | Graph-based agentic system for LangChain  | [LangGraph Docs](https://docs.langgraph.dev) |

---

## 👤 Author

Created by [Samir Akram OUNIS](https://github.com/your-username)
For training on **Agentic Programming Fundamentals**

--- 

## 📄 License

MIT License
