from fastapi import FastAPI, HTTPException, Header
from rag.retriever import retrieve_cases
from rag.gemini_reasoner import ask_gemini
from rag.symptom_extractor import process_input
import os
import time

app = FastAPI()

API_SECRET = os.getenv("API_SECRET", "my-secret-key")

@app.get("/")
def home():
    return {"message": "Medical AI API running"}

# 🔥 NEW CHAT ENDPOINT
@app.post("/chat")
def chat(
    data: dict,
    x_api_key: str = Header(None)
):
    # ⏱️ START TIMER
    start_time = time.time()

    # 🔐 API protection
    if x_api_key != API_SECRET:
        raise HTTPException(status_code=401, detail="Unauthorized")

    user_text = data.get("message", "")
    lang = data.get("lang", "en")  # from app

    # 🔍 STEP 1: extract symptoms
    symptoms = process_input(user_text)

    # ❌ If no valid symptom → ask again
    if not symptoms:

        # ⏱️ END TIMER
        end_time = time.time()
        latency_ms = (end_time - start_time) * 1000

        print(f"Response Latency: {latency_ms:.2f} ms")

        return {
            "status": "ask_again",
            "lang": lang
        }

    # 🔍 STEP 2: retrieve cases
    cases = retrieve_cases(symptoms)

    # 🤖 STEP 3: Gemini reasoning (language aware)
    reasoning = ask_gemini(symptoms, cases, lang)

     # ⏱️ END TIMER
    end_time = time.time()

    # 📊 CALCULATE LATENCY
    latency_ms = (end_time - start_time) * 1000

    # 🖥️ PRINT TO TERMINAL
    print(f"Response Latency: {latency_ms:.2f} ms")

    return {
        "status": "ok",
        "lang": lang,
        "symptoms": symptoms,
        "ai_reasoning": reasoning
    }