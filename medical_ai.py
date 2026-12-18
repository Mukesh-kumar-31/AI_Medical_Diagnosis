
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Educational medical information database
medical_data = [
    {
        "topic": "Fever",
        "keywords": "fever high temperature body heat chills",
        "information": (
            "Fever is an increase in body temperature. "
            "It can occur for many reasons, including infections. "
            "Monitor your temperature and stay hydrated. "
            "Consult a healthcare professional if fever persists "
            "or is accompanied by concerning symptoms."
        )
    },
    {
        "topic": "Headache",
        "keywords": "headache head pain migraine pain in head",
        "information": (
            "Headaches can have several causes, such as tension, "
            "dehydration or migraine. Rest and adequate hydration "
            "may help. A new, sudden and extremely severe headache "
            "needs urgent medical assessment."
        )
    },
    {
        "topic": "Cough",
        "keywords": "cough dry cough throat irritation",
        "information": (
            "Cough can occur due to respiratory infections, "
            "allergies and other causes. Its duration and associated "
            "symptoms are important. Consult a doctor if it persists "
            "or becomes concerning."
        )
    },
    {
        "topic": "Stomach discomfort",
        "keywords": "stomach pain abdominal pain stomach ache",
        "information": (
            "Stomach discomfort can have many causes. The location, "
            "duration and severity matter. Severe or worsening "
            "abdominal pain needs prompt medical assessment."
        )
    },
    {
        "topic": "Sore throat",
        "keywords": "sore throat throat pain difficulty swallowing",
        "information": (
            "A sore throat may occur with infections or irritation. "
            "Rest and fluids may provide comfort. Difficulty breathing "
            "or inability to swallow needs urgent medical attention."
        )
    },
    {
        "topic": "General health",
        "keywords": "health wellness hydration sleep nutrition exercise",
        "information": (
            "General health includes adequate sleep, balanced nutrition, "
            "hydration and regular physical activity. Individual needs "
            "vary, so consult a healthcare professional for personal advice."
        )
    }
]

texts = [
    item["keywords"] + " " + item["topic"]
    for item in medical_data
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(texts)

# Emergency warning phrases
emergency_keywords = [
    "chest pain",
    "difficulty breathing",
    "trouble breathing",
    "cannot breathe",
    "severe bleeding",
    "unconscious",
    "not responding",
    "seizure",
    "face drooping",
    "sudden weakness",
    "sudden numbness",
    "stroke",
    "blue lips"
]


def analyze_symptoms(user_text):

    text = user_text.lower()

    # Emergency warning detection
    for keyword in emergency_keywords:
        if keyword in text:
            return {
                "topic": "Emergency Warning",
                "score": 0,
                "information": (
                    "Your message mentions a potential emergency "
                    "warning sign. Please seek emergency medical "
                    "help immediately. In India, call 112 or go "
                    "to the nearest emergency department. "
                    "Do not wait for this application to assess you."
                ),
                "warning": True
            }

    # NLP text matching
    user_vector = vectorizer.transform([text])

    similarity = cosine_similarity(
        user_vector,
        tfidf_matrix
    )

    best_match = similarity.argmax()
    confidence = similarity[0][best_match]

    # Avoid returning unrelated information
    if confidence < 0.12:
        return {
            "topic": "No Relevant Information Found",
            "score": round(float(confidence) * 100, 2),
            "information": (
                "The system could not find sufficiently relevant "
                "information. Please consult a qualified healthcare "
                "professional for guidance."
            ),
            "warning": False
        }

    item = medical_data[best_match]

    return {
        "topic": item["topic"],
        "score": round(float(confidence) * 100, 2),
        "information": item["information"],
        "warning": False
    }
