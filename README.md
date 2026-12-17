# 🎓 student helper agent

An AI-powered Student Helper Agent built using **LangChain, Groq, and Streamlit**.

## Overview

Student Helper Agent is designed to assist students with their study-related tasks through an interactive AI-powered chat interface.

## Live Demo

[Open student-helper-agent](https://student-apper-agent-afwkywwikepnrvfshukq8x.streamlit.app/)

## Features

- Course Schedule: Get class timings for different courses.
- AI Term Explanation: Understand AI and programming terminology.
- Study Hours Calculator: Estimate total study hours.
- Quiz Questions: Generate study-related quiz questions.
- Conversation Memory: Maintain context across conversations.
- Streaming Responses: Display agent responses incrementally.

## Tech Stack

- Python
- LangChain
- LangGraph
- Groq
- Streamlit
- Pydantic

## Project Structure

```text
Student-Helper-Agent/
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Student-Helper-Agent
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

5. Run the application:

```bash
streamlit run app.py
```

## Author

M. Hammad Shahbaz
