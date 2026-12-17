
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel, Field


# Environment Setup

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

print("ENV file exists:", env_path.exists())
print("Groq API key loaded:", bool(os.getenv("GROQ_API_KEY")))


# LLM Setup

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

print("Student Helper Agent Setup Successful!")


# Tool 1: Course Schedule

SCHEDULE = {
    "python": "Monday & Wednesday, 7-9 PM",
    "langchain": "Saturday, 3-6 PM"
}


@tool
def course_schedule(course: str) -> str:
    """Get the class timing for a given course."""

    return SCHEDULE.get(
        course.lower(),
        "Course not found"
    )


# Tool 2: Define AI Terms

GLOSSARY = {
    "agent": "An LLM that uses tools in a loop",
    "tool": "A function the model can call"
}


@tool
def define_term(term: str) -> str:
    """Explain an AI term in one simple line."""

    return GLOSSARY.get(
        term.lower(),
        "Not in glossary"
    )


# Tool 3: Calculate Study Hours

@tool
def study_hours(topics: int, hours_per_topic: float) -> str:
    """Calculate total study hours for given topics."""

    total = topics * hours_per_topic

    return f"{total} hours in total"


# Homework Tool: Quiz Questions

QUIZ_QUESTIONS = {
    "python": "What is the difference between a list and a tuple in Python?",
    "machine learning": "What is the difference between supervised and unsupervised learning?",
    "sql": "What is the purpose of a JOIN in SQL?"
}


@tool
def quiz_question(topic: str) -> str:
    """Give one quiz question about a study topic."""

    return QUIZ_QUESTIONS.get(
        topic.lower(),
        "No quiz question available for this topic."
    )


# System Prompt

SYSTEM_PROMPT = """
You are a friendly Student Helper Agent.

Your responsibilities:
- Answer class timing questions.
- Explain AI and programming terms.
- Calculate study hours.
- Provide quiz questions.
- Help students with study-related questions.

Use the available tools whenever needed.

If required information is missing, ask the student.

Keep answers short, simple and beginner-friendly.
"""


# Student Helper Agent with Memory

agent = create_agent(
    model=llm,
    tools=[
        course_schedule,
        define_term,
        study_hours,
        quiz_question
    ],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),
    middleware=[
        SummarizationMiddleware(
            model=llm,
            trigger=("messages", 10),
            keep=("messages", 5)
        )
    ]
)


# Structured Study Plan

class StudyPlan(BaseModel):
    topics: list[str] = Field(
        description="List of study topics"
    )

    hours_per_topic: float = Field(
        description="Hours required for each topic"
    )

    total_hours: float = Field(
        description="Total study hours"
    )

    tip: str = Field(
        description="A useful study tip"
    )


planner = create_agent(
    model=llm,
    tools=[study_hours],
    system_prompt="You create short and practical study plans.",
    response_format=ToolStrategy(StudyPlan)
)


# Conversation Configuration

config = {
    "configurable": {
        "thread_id": "student-1"
    }
}


# Normal Student Helper Conversation

def ask(question: str):
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        config
    )

    print(result["messages"][-1].content)


# Structured Study Plan Function

def ask_plan(question: str):
    result = planner.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        }
    )

    print(result["structured_response"])


# Streaming Function

def ask_stream(question: str):
    for chunk in agent.stream(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        config,
        stream_mode="updates"
    ):
        print(chunk)


# Interactive Terminal Chat

if __name__ == "__main__":

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        ask(question)

ask_plan("Plan Python basics with 5 topics, 2 hours per topic.")