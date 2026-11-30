🔍 AI Research Agent

1. Project Title

AI Research Agent – Automated Web Research and Report Generation System

2. Project Description

AI Research Agent is a web-based application developed using Python and Streamlit.

It helps users search for information on the internet, collect information from different websites, analyze the collected content, and generate research reports in PDF format.

The main aim of this project is to reduce the time and effort required for manual research.

3. Features

- Web Search: Search for information on any research topic using Tavily API.
- Website Extraction: Extract useful information from websites.
- Text Analysis: Identify important keywords and useful sentences from collected information.
- Research Report: Generate structured research analysis.
- PDF Generation: Download research reports in PDF format.
- User Interface: Simple and interactive Streamlit dashboard.
- Database: Store research topics and analysis using SQLite (database functionality is available in the backend).

4. Technologies Used

Technology| Purpose
Python| Main programming language
Streamlit| Web application interface
Tavily API| Internet search and website extraction
SQLite| Database management
OpenAI Python Package| AI integration support
Requests| API communication
Python-dotenv| Environment variable management
ReportLab| PDF report generation
BeautifulSoup4| HTML processing support

5. Project Structure

AI_Research_Agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── modules/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── research.py
│   └── history.py
│
├── services/
│   ├── __init__.py
│   ├── ai_service.py
│   ├── search_service.py
│   ├── extraction_service.py
│   ├── report_service.py
│   └── history_service.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
├── reports/
│
└── research_history.db

6. Installation Steps

Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Step 2: Open the project folder

Open the project folder in VS Code or your preferred code editor.

Step 3: Create a virtual environment

python -m venv .venv

Step 4: Activate the virtual environment

For Windows:

.venv\Scripts\activate

Step 5: Install required packages

pip install -r requirements.txt

7. Environment Setup

Create a file named ".env" in the main project folder.

Add your API keys:

TAVILY_API_KEY=your_tavily_api_key
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini

Get your Tavily API key from:

https://tavily.com/

Keep your API keys private. Never share your actual ".env" file.

8. How to Run the Application

After completing the installation and environment setup, follow these steps.

Step 1: Activate your virtual environment.

Step 2: Open the terminal in the project folder.

Step 3: Run the following command:

streamlit run app.py

Step 4: The application will open in your web browser.

Step 5: Navigate through the Dashboard and Research sections.

Step 6: Enter a research topic, search for information, and generate a PDF report.

9. Future Enhancements

- Integrate OpenAI for advanced AI-generated research summaries.
- Implement a complete research history page.
- Add dynamic dashboard statistics.
- Improve PDF report design.
- Add source comparison and credibility checking.
- Support multiple report formats.
- Improve research accuracy and performance.

---

Developed using Python, Streamlit, Tavily API and SQLite.

AI Research Agent – Research Smarter, Learn Faster.