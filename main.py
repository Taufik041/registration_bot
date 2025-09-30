from fastapi import FastAPI
from test import classify_message
import asyncio
import json

questions = {
    "book_appointment": "Would you like to book an appointment?",
    "upcoming_appointments": "Here are your upcoming appointments.",
    "previous_appointments": "Here are your previous appointments.",
    "all_appointments": "Here are all your appointments.",
    "book_appointment_suggestion": "Would you like to book an appointment based on your symptoms?"
}
arr = ["9556258909"]
app = FastAPI()

@app.get("/message")
def read_message():
    return {"message": "Hello from registration-bot!"}


@app.post("/message")
async def register_user(data):
    print(data)
    message, username = data.split('$')    
    username = username[2:]
    if message == "dict":
        return {"message": "Please provide a valid message."}
    if message == "string":
        return "string"
    model_output = await classify_message(message)
    model_output = json.loads(model_output)
    if isinstance(model_output, dict):
        print("here")
        print(model_output)
        return {"message": f"{questions.get(model_output.get("intent", ""))} on {model_output.get("date", "")} with {model_output.get("doctor_name", "")}" or "Sorry try again!"}
    model_output = str(model_output).strip().lower()
    return {"message": model_output}

@app.post("/status")
def get_status(message:dict):
    print("***********************status***********************")
    print(message)
    print("***********************status***********************")
    return None

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)