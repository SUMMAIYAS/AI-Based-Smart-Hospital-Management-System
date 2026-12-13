
from django.shortcuts import render

def ai_assistant(request):
    department = ""
    message = ""
    emergency = False

    if request.method == "POST":
        print("FORM SUBMITTED")
        symptoms = request.POST.get("symptoms", "").lower().strip()

        emergency_words = [
            "chest pain",
            "difficulty breathing",
            "cannot breathe",
            "unconscious",
            "severe bleeding"
        ]

        if any(word in symptoms for word in emergency_words):
            emergency = True
            department = "Emergency Department"
            message = "Seek emergency medical help immediately."

        elif "skin" in symptoms or "rash" in symptoms or "itching" in symptoms:
            department = "Dermatology"
            message = "Please consult a qualified doctor."

        elif "eye" in symptoms or "vision" in symptoms:
            department = "Ophthalmology"
            message = "Please consult a qualified doctor."

        elif "tooth" in symptoms or "teeth" in symptoms:
            department = "Dentistry"
            message = "Please consult a qualified doctor."

        elif "stomach" in symptoms or "digestion" in symptoms:
            department = "Gastroenterology"
            message = "Please consult a qualified doctor."

        elif "cough" in symptoms or "cold" in symptoms:
            department = "General Medicine"
            message = "Please consult a qualified doctor."

        elif "headache" in symptoms or "fever" in symptoms:
            department = "General Medicine"
            message = "Please consult a qualified doctor."

        else:
            department = "General Medicine"
            message = "Please consult a qualified doctor."

    return render(request, "ai_assistant.html", {
        "department": department,
        "message": message,
        "emergency": emergency
    })
