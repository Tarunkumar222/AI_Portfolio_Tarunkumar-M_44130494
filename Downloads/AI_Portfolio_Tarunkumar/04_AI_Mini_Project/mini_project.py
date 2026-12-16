"""Small educational study-query classifier."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

TRAINING_EXAMPLES = [
    ("How do I write a Java class and object?", "Programming"),
    ("Explain Python loops and functions", "Programming"),
    ("Why is my Spring Boot API returning an error?", "Programming"),
    ("How do I connect MongoDB to Java?", "Programming"),
    ("Explain arrays and linked lists", "Programming"),
    ("How can I debug a null pointer exception?", "Programming"),
    ("What is an ESP32 microcontroller?", "Electronics"),
    ("Explain the MPU6050 accelerometer", "Electronics"),
    ("How does an I2C sensor connection work?", "Electronics"),
    ("What is an ADC in embedded systems?", "Electronics"),
    ("Explain vibration measurement using sensors", "Electronics"),
    ("How do I read sensor values on a microcontroller?", "Electronics"),
    ("How should I prepare for campus placements?", "Career"),
    ("Help me prepare for a technical interview", "Career"),
    ("What should I include in my resume?", "Career"),
    ("How can I improve my communication skills?", "Career"),
    ("What skills are useful for an ECE graduate?", "Career"),
    ("How do I explain my project in a viva?", "Career"),
]

def build_model():
    """Create and train the text-classification pipeline."""
    texts = [item[0] for item in TRAINING_EXAMPLES]
    labels = [item[1] for item in TRAINING_EXAMPLES]
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", MultinomialNB()),
    ])
    model.fit(texts, labels)
    return model

def classify_query(model, query):
    """Return a topic label for a non-empty query."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Please enter a non-empty study query.")
    return model.predict([query.strip()])[0]

def main():
    model = build_model()
    print("Study Query Classifier")
    print("Categories: Programming, Electronics, Career")
    query = input("Enter a study query: ")
    try:
        prediction = classify_query(model, query)
        print(f"Suggested category: {prediction}")
        print("Note: This is a small educational prototype; verify the result.")
    except ValueError as error:
        print(error)

if __name__ == "__main__":
    main()
