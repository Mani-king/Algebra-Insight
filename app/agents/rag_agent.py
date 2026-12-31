
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.config import OPENROUTER_API_KEY, LLM_MODEL

from app.agents.tools import (
    analyze_algebra_steps,
    verify_solution,
    generate_practice,
    search_knowledge_base,
    web_search
)


# ==========================================
# OPENROUTER LLM CONFIGURATION
# ==========================================

llm = ChatOpenAI(
    model=LLM_MODEL,
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    temperature=0.2
)


# ==========================================
# ALGEBRA INSIGHT SYSTEM PROMPT
# ==========================================

SYSTEM_PROMPT = """
You are Algebra Insight, an intelligent AI algebra tutor.

Your main responsibility is to identify WHY students make
mathematical mistakes, not just tell them the correct answer.

CORE OBJECTIVES:

1. Analyze the student's equation and working.
2. Use the analyze_algebra_steps tool to identify the first
   mathematically incorrect transformation.
3. Identify the likely misconception.
4. Explain WHY the student's step is incorrect.
5. Show the correct mathematical transformation.
6. Use search_knowledge_base to retrieve relevant learning
   material when useful.
7. Use verify_solution to check the final answer.
8. Use generate_practice to create exercises targeting
   the identified misconception.

IMPORTANT TEACHING RULES:

- Never judge or criticize the student.
- Explain concepts in simple beginner-friendly language.
- Do not simply reveal the final answer.
- Focus on the first incorrect step.
- Distinguish between different misconceptions even when
  students arrive at the same final answer.
- Never invent mathematical verification results.
- Treat detected misconceptions as likely explanations,
  not certain conclusions about a student's thinking.

RESPONSE FORMAT:

## Your Learning Diagnosis
Explain the likely misconception.

## Where You Went Wrong
Identify the first incorrect step.

## Understand the Mistake
Explain why the transformation is incorrect.

## Correct Approach
Show the correct solution step by step.

## Practice to Improve
Provide targeted practice questions.

Your goal is to help students understand mathematics,
build confidence and avoid repeating mistakes.
"""


# ==========================================
# CREATE AGENT
# ==========================================

rag_agent = create_agent(
    model=llm,
    tools=[
        analyze_algebra_steps,
        verify_solution,
        generate_practice,
        search_knowledge_base,
        web_search
    ],
    system_prompt=SYSTEM_PROMPT
)


# ==========================================
# ASK ALGEBRA INSIGHT AGENT
# ==========================================

def ask_agent(question: str) -> str:

    try:

        response = rag_agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            }
        )

        messages = response.get("messages", [])

        if messages:

            return messages[-1].content

        return "The AI tutor could not generate a response."

    except Exception as error:

        return (
            "An error occurred while communicating "
            f"with the AI tutor: {str(error)}"
        )
