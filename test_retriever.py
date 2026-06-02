from rag.retriever import retrieve_cases

test_cases = [
    {
        "input_symptoms": {
            "fever": 1,
            "headache": 1,
            "muscle_pain": 1,
            "skin_rash": 1
        },
        "expected_disease": "Dengue"
    },
    {
        "input_symptoms": {
            "fever": 1,
            "cough": 1,
            "fatigue": 1,
            "headache": 1,
            "muscle_pain": 1
        },
        "expected_disease": "Influenza"
    },
    {
        "input_symptoms": {
            "fever": 1,
            "cough": 1,
            "fatigue": 1,
            "loss_smell": 1,
            "loss_taste": 1
        },
        "expected_disease": "COVID-19"
    },
    {
        "input_symptoms": {
            "fever": 1,
            "headache": 1,
            "nausea": 1,
            "vomiting": 1
        },
        "expected_disease": "Malaria"
    },
    {
        "input_symptoms": {
            "fever": 1,
            "cough": 1,
            "fatigue": 1,
            "muscle_pain": 1
        },
        "expected_disease": "Pneumonia"
    }
]

correct = 0

for i, test in enumerate(test_cases, start=1):
    top_cases = retrieve_cases(test["input_symptoms"])

    if len(top_cases) == 0:
        predicted = "No Match"
    else:
        predicted = top_cases[0]["disease"]

    expected = test["expected_disease"]

    if predicted == expected:
        correct += 1
        result = "Correct"
    else:
        result = "Wrong"

    print(f"\nTest Case {i}")
    print("Input Symptoms    :", test["input_symptoms"])
    print("Expected Disease  :", expected)
    print("Predicted Disease :", predicted)
    print("Result            :", result)

accuracy = (correct / len(test_cases)) * 100

print("\nTotal Test Cases:", len(test_cases))
print("Correct Predictions:", correct)
print(f"Accuracy: {accuracy:.2f}%")