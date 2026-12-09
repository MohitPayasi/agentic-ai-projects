# Agentic AI Projects

A stateful Agentic AI Chatbot built with **LangGraph**, **LangChain (`langchain-groq`)**, **Groq**, and **Streamlit**.

## Project Structure

```text
agentic-ai-projects/
├── app.py
├── requirements.txt
├── README.md
└── src/
    └── langgraphagenticai/
        ├── main.py
        ├── graph/
        │   └── graph_builder.py
        ├── llm/
        │   └── groqllm.py
        ├── nodes/
        │   └── basic_chatbot_node.py
        ├── state/
        │   └── state.py
        ├── tools/
        └── ui/
            ├── uiconfig.py
            ├── uiconfigfile.ini
            └── streamlitui/
                ├── loadui.py
                └── display_result.py
```

## Setup & Run Locally

1. Activate the virtual environment (PowerShell):

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:

   ```powershell
   streamlit run app.py
   ```

4. Open the app in your browser at:

   - Local URL: `http://localhost:8501`
