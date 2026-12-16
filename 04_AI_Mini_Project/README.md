# Mini-project: Study Query Classifier

## Objective
Build a small machine-learning prototype that classifies a short student query into one of three broad topics:
- Programming
- Electronics
- Career preparation

## Method
The project uses a scikit-learn pipeline with TF-IDF text features and a Multinomial Naive Bayes classifier. It is trained on a small, hand-written demonstration dataset included in the source code.

## Setup
```bash
python -m pip install -r requirements.txt
python mini_project.py
```

## Run tests
From the repository root:
```bash
python -m unittest discover -s 04_AI_Mini_Project -p "test_*.py" -v
```

## Limitations
- The training examples are small and manually written.
- The classifier may fail on unfamiliar wording or queries with multiple topics.
- The output is a topic suggestion, not expert advice.
- Do not use it for grading, admissions, hiring, health, or other high-impact decisions.
- Add more representative data and evaluate on a separate dataset before making performance claims.
