# 🤖 Multi-Tool Autonomous ReAct Agent

A production-ready implementation of an autonomous execution agent built using the **ReAct (Reason, Act, Observe)** framework. This system utilizes the latest `langchain` paradigms paired with the high-speed **Groq Llama-3.1** inference engine to intelligently orchestrate multiple local calculations, system lookups, and third-party API integrations based on un-structured user requests.

## 🛠️ System Architecture & Tools
The agent acts as a centralized reasoning brain that breaks down user instructions into step-by-step logic gates. It is natively equipped with 5 specialized tools:

1. **Calculator:** Evaluates mathematical string expressions safely using strict arithmetic validation rules.
2. **System DateTime:** Dynamically grabs local machine timezone data for temporal context matching.
3. **Live Dictionary API:** Connects via a live HTTP requests architecture to `api.dictionaryapi.dev` to fetch semantic definitions.
4. **Wikipedia Search:** A factual retrieval wrapper optimizing generalized encyclopedia context extractions.
5. **Arxiv Research Search:** Connects directly to academic pre-prints to pull technical paper summaries and machine learning abstracts.

---

## 🚀 Local Installation & Setup

This project uses `uv` for lightning-fast virtual environment initialization and package management.

### 1. Clone & Initialize Environment
```bash
# Initialize and activate the virtual environment
uv venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate