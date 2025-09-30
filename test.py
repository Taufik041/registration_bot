from openai import AsyncOpenAI
import os
import asyncio
from datetime import datetime


client = AsyncOpenAI(
    api_key = os.getenv("OPENAI_API_KEY")
)

async def classify_message(user_message: str):
    today = datetime.now().strftime("%Y-%m-%d")
    system_prompt = f"""
    You are an assistant that classifies patient messages into intents:
    - "book_appointment"
    - "upcoming_appointments"
    - "previous_appointments"
    - "all_appointments"
    - "book_appointment_suggestion" (use this when user describes symptoms or illness)
    - "greet" (for greetings. example hi, hello, hey)
    - "yes" (for responses indicating agreement example: okay, sure, yes)
    - "no" (for responses indicating disagreement example: no, not really, never)
    If none of these match, return "-1".

    Rules:
    - Today's date is {today}.
    - If intent is "book_appointment", also extract:
        - Date (convert relative dates like "next Sunday" into absolute YYYY-MM-DD, relative to today's date)
        - Doctor's name if provided (e.g., "Dr. X")
    - If intent is "book_appointment_suggestion", respond with:
        {{"intent": "book_appointment_suggestion", "message": "Would you like to book an appointment?"}}
    - Always return valid JSON only.
    """

    user_prompt = f"Message: {user_message}"

    response = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    # For testing purposes
    async def main():
        result = await classify_message("hdwewewei")
        print(result)

    asyncio.run(main())
# -------------------------------
# Examples
# print(classify_message("I have fever"))
# -> "would you like to book an appointment?"

# print(classify_message("Show my appointments"))
# # -> {"intent": "all_appointments"}

# print(classify_message("My upcoming appointments"))
# # -> {"intent": "upcoming_appointments"}

# print(classify_message("I would like to book an appointment on Sunday with Dr X"))
# # -> {"intent": "book_appointment", "date": "2025-09-21", "doctor": "Dr X"}
