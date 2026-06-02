from rag.load_data import load_dataset

dataset = load_dataset()

def retrieve_cases(user_symptoms):
    results = []

    for case in dataset:
        score = 0

        # Count matching symptoms
        for symptom in user_symptoms:
            if symptom in case and case[symptom] == user_symptoms[symptom]:
                score += 1

        # Append as tuple (score, case)
        results.append((score, case))

    # Sort by score descending
    results.sort(key=lambda x: x[0], reverse=True)

    # Take top 3 cases
    top_cases = [case for score, case in results[:3]]

    return top_cases