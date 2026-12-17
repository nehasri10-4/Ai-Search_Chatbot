# 🤖 AI Search Chatbot

An AI-powered web search chatbot built using **Python, Streamlit, Pydantic AI, Groq, and Tavily**. It allows users to ask questions and receive AI-generated responses supported by web search.

## 🚀 Features

- AI-powered question answering
- Real-time web search using Tavily
- Groq LLM integration
- Interactive Streamlit chat interface
- Conversation history
- Clear chat functionality

## 🛠️ Technologies Used

- Python
- Streamlit
- Pydantic AI
- Groq
- Tavily Search API
- Python-dotenv

## 📂 Project Structure

```text
AI-Search_Chatbot/
│
├── SearchAgent.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nehasri10-4/Ai-Search_Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd Ai-Search_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 🔑 API Key Configuration

Create a `.env` file in the project folder and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys from:

- [Groq Console](https://console.groq.com/)
- [Tavily](https://tavily.com/)

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

## ▶️ Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The chatbot will open in your browser.

## 🔄 How It Works

1. The user enters a question through the Streamlit interface.
2. The frontend sends the question to the AI agent.
3. Pydantic AI manages the agent and its Tavily search tool.
4. Tavily retrieves relevant web search information.
5. The Groq language model generates a response.
6. Streamlit displays the answer and maintains conversation history.

## 👩‍💻 Author

**Nehasri**

GitHub: [nehasri10-4](https://github.com/nehasri10-4)

---

*Built as a hands-on project to explore AI agents, web search integration, and chatbot development.*
