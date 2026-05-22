from openai import OpenAI

from dotenv import load_dotenv

import os


load_dotenv()


client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY")
)


def classify_issue(query):

    query_lower = query.lower()

    # SECURITY / LEGAL
    if any(word in query_lower for word in [
        "hack",
        "data leak",
        "privacy",
        "security",
        "suing",
        "lawsuit",
        "court",
        "lawyer"
    ]):

        return {
            "intent": "Security Breach / Legal Complaint",
            "priority": "High"
        }

    # BILLING
    elif any(word in query_lower for word in [
        "refund",
        "payment",
        "charged",
        "billing",
        "subscription"
    ]):

        return {
            "intent": "Billing Issue",
            "priority": "Medium"
        }

    # TECHNICAL
    elif any(word in query_lower for word in [
        "error",
        "bug",
        "not working",
        "failed",
        "issue"
    ]):

        return {
            "intent": "Technical Support",
            "priority": "Medium"
        }

    # ACCOUNT
    elif any(word in query_lower for word in [
        "login",
        "password",
        "account"
    ]):

        return {
            "intent": "Account Support",
            "priority": "Low"
        }

    # DEFAULT
    return {
        "intent": "General Customer Support",
        "priority": "Low"
    }