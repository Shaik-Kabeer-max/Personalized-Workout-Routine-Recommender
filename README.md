# Personalized Workout Routine Recommender

A Machine Learning-based application that recommends personalized workout activities based on users' available time, activity preferences, and workout history.

## 1. Project Overview

The Personalized Workout Routine Recommender is a Machine Learning-based application designed to suggest suitable workout activities according to individual user preferences, available time, and previous workout patterns.

The system combines Random Forest, K-Nearest Neighbours (KNN), and Collaborative Filtering techniques to generate personalized workout recommendations.

It also incorporates weekly variety constraints to avoid repeatedly recommending activities that users have already completed during the selected week.

## 2. Project Objectives

- Recommend personalized workout activities.
- Predict workout completion using Machine Learning.
- Combine Random Forest and Collaborative Filtering.
- Prevent repetitive recommendations using weekly variety constraints.
- Handle new users and regular users differently.
- Store workout records using SQLite.
- Provide recommendations through an interactive web application.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning algorithms |
| FastAPI | Backend API development |
| SQLite | Database management |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Joblib | Model serialization |
| SciPy | Sparse matrix operations |
| Jupyter Notebook | Data exploration and model evaluation |

## 4. Machine Learning Algorithms

### Random Forest Classifier

Predicts whether a user is likely to complete a planned workout based on available features.

### K-Nearest Neighbours (KNN)

Identifies similar users based on their workout activity patterns.

### Collaborative Filtering

Uses similarities between users to generate personalized recommendations.

### Hybrid Recommendation System

Combines Random Forest and KNN recommendation scores.

- Random Forest Weight: 40%
- KNN Weight: 60%

The hybrid approach combines workout completion predictions with user similarity-based recommendations.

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

**Note:** The SQLite database contains one additional test record created during application testing.

## 7. Model Evaluation

### Model Accuracy Comparison

| Model | Accuracy |
|---|---:|
| Favourite-only Baseline | 59% |
| Random Forest | 79% |

### Random Forest Classification Results

| Metric | Completed Class |
|---|---:|
| Recall | 0.71 |
| F1-Score | 0.73 |

### Hybrid Recommendation Top 3

1. Walking
2. Cardio
3. Yoga

**Important:** Recommendation scores represent ranking values, not calibrated workout completion probabilities.

The evaluation results are based on the current synthetic dataset and may differ when tested with real-world data.

## 8. User Classification

Users are classified based on their workout history:

- **New User:** Fewer than 3 workout records.
- **Regular User:** 3 or more workout records.

New users receive favourite-based recommendations, while regular users receive hybrid recommendations.

This classification uses workout-record count as a proxy for user experience.

## 9. Weekly Variety

The system checks activities already completed by a user during the selected week.

Previously completed activities are removed from the recommendation ranking to encourage workout variety.

This helps reduce repetitive recommendations and encourages users to explore different activities.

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
├── README.md
└── .gitignore
```

## 11. Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shaik-Kabeer-max/Personalized-Workout-Routine-Recommender.git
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

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Start FastAPI Backend

```bash
uvicorn app.main:app --reload
```

### Step 7: Access API Documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

Backend URL:

http://127.0.0.1:8000

### Step 8: Run Frontend

Open `frontend/index.html` using VS Code Live Server.

The frontend communicates with the FastAPI backend to retrieve workout recommendations.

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
- Recommendation scores are ranking indicators rather than calibrated probabilities.
- User classification currently uses workout-record count as a proxy for user experience.
- The recommendation system requires further evaluation with real user feedback.

## 14. Conclusion

The Personalized Workout Routine Recommender demonstrates how Machine Learning, Collaborative Filtering, and hybrid recommendation techniques can be combined to generate personalized workout activity suggestions.

The application integrates a FastAPI backend, SQLite database, trained Machine Learning models, and an interactive frontend to provide a complete workout recommendation system.

This project demonstrates practical implementation of data preprocessing, Machine Learning, recommendation systems, model evaluation, database integration, and API development.
