import time
import random
from datetime import datetime, timedelta
try:
    from google import genai
except ImportError:
    print("Warning: google-genai not installed. Install with 'pip install google-genai'")

import os
import time
from datetime import datetime, timedelta

try:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
except NameError:
    client = None


def ask_gemini(symptoms, cases, lang="en"):
    """
    symptoms: dict
    cases: list
    lang: "en" or "ms"
    """

    if client is None:
        raise Exception("Gemini client not initialized.")

    context = "\n".join([f"{c}" for c in cases])

    # 🔥 ENGLISH PROMPT
    if lang == "en":
        prompt = f"""
You are a medical assistant AI designed to help users understand their symptoms and provide safe preliminary guidance.
Do not provide a final medical diagnosis. Always encourage professional consultation.

Constraint:
1. Provide the response as a final, informative statement.
2. DO NOT ask any follow-up questions.
3. One-way communication only.

User Medical Details:
{context}

User Symptoms:
{symptoms}

Tasks:
1. Identify possible conditions (NOT diagnosis)
2. Explain clearly
3. Provide self-care advice
4. Indicate danger signs

Response Structure:
- Possible Causes
- Explanation
- Recommended Actions
- When to See a Doctor
- Emergency Warning
- Disclaimer
"""

    # 🔥 BAHASA MELAYU PROMPT
    else:
        prompt = f"""
Anda adalah pembantu AI perubatan yang membantu pengguna memahami simptom mereka dan memberi panduan awal yang selamat.
JANGAN berikan diagnosis muktamad. Sentiasa galakkan pengguna berjumpa doktor.

Syarat:
1. Berikan jawapan dalam bentuk penerangan lengkap.
2. JANGAN tanya soalan susulan.
3. Komunikasi satu hala sahaja.

Maklumat Kes (dataset):
{context}

Data Simptom Pengguna:
{symptoms}

Tugas:
1. Kenal pasti kemungkinan penyakit (BUKAN diagnosis)
2. Terangkan secara mudah difahami
3. Berikan cadangan penjagaan diri
4. Nyatakan tanda bahaya
5. Ringkaskan jangan terlalu panjang

Struktur Jawapan:
- Kemungkinan Punca
- Penerangan
- Tindakan Disyorkan
- Bila Perlu Jumpa Doktor
- Amaran Kecemasan
- Penafian: Ini bukan diagnosis perubatan. Sila rujuk doktor.
"""

    start_time = datetime.now()
    max_duration = timedelta(seconds=60)
    attempt = 0
    wait_time = 2

    while datetime.now() - start_time < max_duration:
        attempt += 1
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text
        except genai.errors.ServerError as e:
            print(f"[Attempt {attempt}] ServerError: {e}. Retrying in {wait_time}s...")
            time.sleep(wait_time)
            wait_time = min(wait_time * 2, 30)
        except Exception as e:
            print(f"[Attempt {attempt}] Other error: {e}. Retrying in {wait_time}s...")
            time.sleep(wait_time)
            wait_time = min(wait_time * 2, 30)

    # If still fails after 5 minutes, just raise to let frontend handle
    raise Exception("Gemini server busy after retries")
