# Personalized Workout Routine Recommender

## 1. Project Overview

The Personalized Workout Routine Recommender is a machine learning-based application that recommends workout activities based on users' available time, preferred activities, and workout history.

The main objective is to improve workout completion by suggesting activities that fit users' schedules and preferences while maintaining weekly workout variety.

## 2. Project Objectives

- Recommend personalized workout activities.
- Predict workout completion using Machine Learning.
- Combine Random Forest and Collaborative Filtering.
- Prevent repetitive recommendations using weekly variety constraints.
- Handle new users and regular users differently.
- Store workout records using SQLite.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- SQLite
- HTML
- CSS
- JavaScript

## 4. Machine Learning Algorithms

### Random Forest Classifier
Predicts whether a user is likely to complete a planned workout.

### K-Nearest Neighbours (KNN)
Identifies similar users based on their workout activity patterns.

### Collaborative Filtering
Uses similarities between users to generate personalized recommendations.

### Hybrid Recommendation System
Combines Random Forest and KNN scores.

- Random Forest Weight: 40%
- KNN Weight: 60%

## 5. Key Features

- Personalized workout recommendations.
- Workout completion prediction.
- Available-time-based workout selection.
- Activity preference matching.
- Weekly workout variety.
- New User and Regular User classification.
- SQLite database integration.
- FastAPI backend.
- Interactive web frontend.

## 6. Dataset Information

The project uses a synthetic workout dataset containing:

- 500 workout records.
- 50 original users.
- 5 workout activities.

### Dataset Features

- User ID
- Workout ID
- Activity
- Planned Duration
- Available Time
- Completion Status
- Workout Date
- Preferred Activity

The SQLite database also contains an additional test record used for application testing.

## 7. Model Evaluation

| Model | Accuracy |
|---|---:|
| Favourite-only Baseline | 59% |
| Random Forest | 79% |

### Random Forest Classification Results

- Completed Recall: 0.71
- Completed F1-Score: 0.73

### Hybrid Recommendation Top 3

1. Walking
2. Cardio
3. Yoga

The recommendation scores represent ranking values, not calibrated completion probabilities.

## 8. User Classification

Users are classified based on workout history:

- New User: Fewer than 3 workout records.
- Regular User: 3 or more workout records.

New users receive favourite-based recommendations, while regular users receive hybrid recommendations.

## 9. Weekly Variety

The system checks activities already completed by a user during the selected week.

Previously completed activities are removed from the recommendation ranking to encourage variety.

## 10. Project Structure

```text
Personalized-Workout-Routine-Recommender/
│
├── app/
│   ├── main.py
│   └── database.py
│
├── data/
│   ├── workout_data.csv
│   └── workout.db
│
├── models/
│   ├── random_forest_model.pkl
│   ├── knn_model.pkl
│   ├── user_activity_matrix.pkl
│   ├── hybrid_recommendation_scores.pkl
│   └── recommendation_engine.pkl
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 02_recommendation_evaluation.ipynb
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── requirements.txt
└── README.md
```

## 11. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone git clone https://github.com/Shaik-Kabeer-max/Personalized-Workout-Routine-Recommender.git
```

### Step 2: Open the Project Folder

```bash
cd Personalized-Workout-Routine-Recommender
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Start FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Step 7: Run Frontend

Open `frontend/index.html` using VS Code Live Server.

## 12. Future Enhancements

- Real-time workout tracking.
- Larger real-world workout datasets.
- Improved recommendation evaluation.
- User authentication.
- Personalized fitness progress dashboard.
- Mobile application integration.

## 13. Limitations

- The current dataset is synthetic.
- Model performance may differ on real-world workout data.
- The recommendation scores are ranking indicators rather than calibrated probabilities.
- User classification currently uses workout-record count as a proxy for user experience.

## 14. Conclusion

The Personalized Workout Routine Recommender demonstrates how Machine Learning, Collaborative Filtering, and hybrid recommendation techniques can be combined to suggest personalized workout activities.

The application integrates a FastAPI backend, SQLite database, and interactive frontend to provide a complete workout recommendation system.
