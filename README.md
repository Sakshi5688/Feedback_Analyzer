# Feedback Pulse – AI-Powered Customer Feedback Analyzer

**Turn customer feedback into actionable insights using Generative AI.**

Feedback Pulse is an AI-powered customer feedback analysis application built using Python, FastAPI, LangChain, and Large Language Models (LLMs).

It analyzes customer reviews and automatically identifies sentiment, satisfaction scores, emotions, urgency levels, key issues, and recommended actions. It also generates polite suggested replies to help businesses respond to customers more effectively.

## Features

- **AI Sentiment Analysis:** Classifies feedback as Positive, Negative, Neutral, or Mixed.
- **Satisfaction Score:** Generates a score between 0 and 100.
- **Emotion Detection:** Identifies the main emotion expressed in feedback.
- **Urgency Detection:** Categorizes feedback into Low, Medium, and High urgency.
- **Category Identification:** Identifies the main feedback category.
- **Key Issue Extraction:** Highlights problems mentioned by customers.
- **Actionable Recommendations:** Suggests actions to address customer concerns.
- **AI-Generated Replies:** Creates polite and relevant customer response suggestions.
- **Bulk Feedback Analysis:** Supports analyzing multiple reviews from separate lines.
- **Voice Input:** Allows users to enter feedback through speech recognition where supported by the browser.
- **Interactive Dashboard:** Displays sentiment distribution, average satisfaction score, urgent reviews, and top feedback categories.
- **Feedback History:** Stores and allows users to search and filter previous analyses.
- **CSV Export:** Exports analyzed feedback and results into a CSV file.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| LangChain | LLM integration and prompt management |
| Groq API | Cloud-based LLM inference |
| Ollama | Local LLM inference |
| Qwen 2.5 | Local language model |
| Pydantic | Structured AI output validation |
| SQLite | Feedback history storage |
| HTML, CSS, JavaScript | Frontend development |

## Project Architecture

```text
                 User Feedback
                       |
                       v
              Feedback Pulse UI
                       |
                       v
                 FastAPI Backend
                       |
                       v
              LangChain Analyzer
                       |
              +--------+--------+
              |                 |
              v                 v
           Groq API           Ollama
              |                 |
              +--------+--------+
                       |
                       v
              Structured AI Output
                       |
             +---------+---------+
             |                   |
             v                   v
        SQLite Database     Dashboard Results
             |
             v
         CSV Export
```

## Project Structure

```text
feedback_analyzer/
│
├── app.py                  # FastAPI application and API routes
├── analyzer.py             # LLM integration and feedback analysis
├── feedback_analyzer.py    # Command-line interface
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Git ignored files
│
├── static/
│   └── index.html          # Frontend interface
│
└── feedback.db             # SQLite database (created locally)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/feedback-pulse-ai.git
```

### 2. Navigate to the project directory

```bash
cd feedback-pulse-ai
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using the example:

**Windows:**
```bash
copy .env.example .env
```

**Mac/Linux:**
```bash
cp .env.example .env
```

Add your Groq API key to the `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get an API key from [Groq Console](https://console.groq.com/).

**Note:** Keep your API key private. Never upload your `.env` file to GitHub.

### 6. Run the application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

## Alternative: Run with Ollama

The application also supports local LLM inference through Ollama when a Groq API key is not configured.

1. Install [Ollama](https://ollama.com/).
2. Download the Qwen 2.5 model:

```bash
ollama pull qwen2.5
```

3. Start Ollama and run the application:

```bash
uvicorn app:app --reload
```

No Groq API key is required when using this option.

## Command-Line Interface

The project also provides a terminal-based interface.

Run:

```bash
python feedback_analyzer.py
```

Enter customer feedback and receive structured AI-generated analysis directly in the terminal.

Type `exit` to quit.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Opens the web application |
| POST | `/api/analyze` | Analyzes customer feedback |
| GET | `/api/history` | Retrieves previous analyses |
| DELETE | `/api/history` | Clears feedback history |
| GET | `/api/export` | Exports feedback history as CSV |

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Future Enhancements

- Advanced analytics and trend visualization.
- Multi-language customer feedback analysis.
- Integration with customer support platforms.
- Automated feedback classification and notifications.
- Advanced reporting and business intelligence dashboards.

## Learning Outcomes

Through this project, I explored:

- Integrating Large Language Models into applications.
- Building AI-powered workflows using LangChain.
- Creating REST APIs using FastAPI.
- Generating structured outputs using Pydantic.
- Working with Groq API and local LLMs through Ollama.
- Storing and retrieving data using SQLite.
- Building interactive dashboards using HTML, CSS, and JavaScript.

## Author

**Sakshi Chavan**

GitHub: [Sakshi5688](https://github.com/Sakshi5688)

---

If you find this project interesting, feel free to explore the repository and share your feedback!