from difflib import get_close_matches

def process_input(text: str):

    text = text.lower()

    symptom_map = {
        "fever": ["fever", "demam"],
        "cough": ["cough", "batuk"],
        "fatigue": ["fatigue", "tired", "letih", "penat"],
        "headache": ["headache", "sakit kepala"],
        "muscle_pain": ["muscle pain", "sakit otot"],
        "nausea": ["nausea", "loya", "mual"],
        "vomiting": ["vomit", "vomiting", "muntah"],
        "diarrhea": ["diarrhea", "cirit-birit"],
        "skin_rash": ["rash", "skin rash", "ruam"],

        # 🔹 Loss of smell
        "loss_smell": [
            "loss of smell",
            "lost smell",
            "cannot smell",
            "no smell",
            "hilang bau"
        ],

        # 🔹 Loss of taste
        "loss_taste": [
            "loss of taste",
            "lost taste",
            "cannot taste",
            "no taste",
            "hilang rasa"
        ]
    }

    detected = {}

    words = text.split()

    # 🔹 Special combined detection
    combined_patterns = [
        "loss of taste and smell",
        "loss of smell and taste",
        "lost taste and smell",
        "lost smell and taste",
        "hilang bau dan rasa",
        "hilang rasa dan bau"
    ]

    found_combined = False

    for pattern in combined_patterns:
        if pattern in text:
            detected["loss_smell"] = 1
            detected["loss_taste"] = 1
            found_combined = True
            break

    for symptom, keywords in symptom_map.items():

        # skip if already detected from combined pattern
        if symptom in detected:
            continue

        detected[symptom] = 0

        # 🔹 Direct match
        for keyword in keywords:
            if keyword in text:
                detected[symptom] = 1
                break

        # 🔹 Fuzzy match / autocorrect
        if detected[symptom] == 0:
            for keyword in keywords:

                keyword_parts = keyword.split()

                matched_parts = 0

                for part in keyword_parts:
                    match = get_close_matches(
                        part,
                        words,
                        n=1,
                        cutoff=0.8
                    )

                    if match:
                        matched_parts += 1

                # enough words matched
                if matched_parts >= max(1, len(keyword_parts) // 2):
                    detected[symptom] = 1
                    break

    # 🔹 Gender detection
    if "female" in text or "perempuan" in text:
        detected["gender"] = "Female"
    elif "male" in text or "lelaki" in text:
        detected["gender"] = "Male"
    else:
        detected["gender"] = "Unknown"

    # 🔹 Check if any symptom detected
    symptom_values = [
        v for k, v in detected.items()
        if k != "gender"
    ]

    if sum(symptom_values) == 0:
        return None

    return detected