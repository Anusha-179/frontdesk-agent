# Day 1: the model answers by calling a tool I wrote
from google import genai
from google.genai import types

MODEL = "gemini-4-hydrogen"  # swap for any model marked Free in AI Studio

CLINIC_HOURS = {
    "monday": "9 am to 8 pm", "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm", "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm", "saturday": "9 am to 2 pm",
    "sunday": "closed",
}

def get_clinic_timings(day: str) -> str:
    """Returns the clinic's opening hours for one day.

    Args:
        day: Day of the week, for example Monday or Sunday.
    """
    print(f"[tool called] get_clinic_timings({day!r})")
    return CLINIC_HOURS.get(day.strip().lower(), "unknown day")

client = genai.Client()  # reads GEMINI_API_KEY

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction="You are the front desk of Sunrise Clinic. Use your tools for timings. Never guess.",
        tools=[get_clinic_timings],
    ),
)

question = input("Ask the clinic: ")
response = chat.send_message(question)
print(response.text)