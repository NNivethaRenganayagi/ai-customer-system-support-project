from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(
    temperature=0
)

prompt = ChatPromptTemplate.from_template(
    """
You are a customer support triage agent.

Classify the issue.

Customer Query:
{query}

Return:

Intent: <intent>
Priority: <Low/Medium/High>
Confidence: <0-1>
"""
)

chain = prompt | llm


def classify_issue(query):

    response = chain.invoke({
        "query": query
    })

    text = response.content

    intent = "General Inquiry"
    priority = "Low"
    confidence = 0.8

    try:

        lines = text.split("\n")

        for line in lines:

            if "Intent:" in line:

                intent = line.split(
                    ":"
                )[1].strip()

            elif "Priority:" in line:

                priority = line.split(
                    ":"
                )[1].strip()

            elif "Confidence:" in line:

                confidence = float(
                    line.split(":")[1].strip()
                )

    except:
        pass

    return {
        "intent": intent,
        "priority": priority,
        "confidence": confidence
    }