import joblib
import pandas as pd
from scipy.sparse import hstack
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .database import get_connection
app = FastAPI(
    title="Personalized Workout Routine Recommender",
    description="AI-based personalized workout recommendation system",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5501",
    "http://localhost:5501"
],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load saved recommendation models
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "recommendation_engine.pkl"

# Load workout dataset from SQLite
connection = get_connection()

df = pd.read_sql_query(
    "SELECT * FROM workouts",
    connection
)

connection.close()

df["workout_date"] = pd.to_datetime(df["workout_date"])

# Count workouts for each user
user_workout_counts = df.groupby("user_id").size().to_dict()

# Load recommendation engine
engine = joblib.load(MODEL_PATH)

print("Recommendation Engine Loaded Successfully!")


# -------------------------------
# User Segmentation
# -------------------------------

def classify_user(user_id):

    workout_count = user_workout_counts.get(user_id, 0)

    if workout_count < 3:
        return "New User"

    else:
        return "Regular User"
# -------------------------------
# New User Recommendation System
# -------------------------------

def get_new_user_recommendations(preferred_activity):

    scores = engine["favourite_scores"].copy()

    # Give preference boost
    scores[preferred_activity] += 0.5

    # Normalize recommendation scores
    scores = scores / scores.max()

    return scores.sort_values(ascending=False)


# -------------------------------
# Weekly Workout History
# -------------------------------

def get_weekly_completed_activities(user_id, week_number):

    user_history = df[
        (df["user_id"] == user_id) &
        (df["workout_date"].dt.isocalendar().week == week_number) &
        (df["completed"] == 1)
    ]

    return user_history["activity"].unique().tolist()


# -------------------------------
# Apply Weekly Variety
# -------------------------------

def apply_weekly_variety(user_id, week_number, scores):

    completed_activities = get_weekly_completed_activities(
        user_id, week_number
    )

    filtered_scores = scores.drop(
        labels=completed_activities,
        errors="ignore"
    )

    return filtered_scores.sort_values(ascending=False)


# -------------------------------
# Random Forest Recommendations
# -------------------------------

def get_rf_scores(user_id, available_time, planned_duration, preferred_activity):

    activities = engine["user_activity"].columns.tolist()

    test_data = pd.DataFrame({
        "activity": activities,
        "planned_duration_minutes": planned_duration,
        "available_time_minutes": available_time,
        "preferred_activity": preferred_activity
    })

    encoded_data = engine["encoder"].transform(
        test_data[["activity", "preferred_activity"]]
    )

    numeric_data = test_data[
        ["planned_duration_minutes", "available_time_minutes"]
    ].values

    final_data = hstack([encoded_data, numeric_data])

    predictions = engine["rf_model"].predict_proba(final_data)[:, 1]

    return pd.Series(
        predictions,
        index=activities
    ).sort_values(ascending=False)


# -------------------------------
# Find Similar Users using KNN
# -------------------------------

def get_similar_users(user_id):

    user_activity = engine["user_activity"]
    knn_model = engine["knn_model"]

    distances, indices = knn_model.kneighbors(
        user_activity.loc[[user_id]]
    )

    similar_users = user_activity.index[indices[0]]

    similar_users = similar_users[similar_users != user_id]

    return similar_users


# -------------------------------
# KNN Recommendation Scores
# -------------------------------

def get_knn_scores(user_id):

    user_activity = engine["user_activity"]

    similar_users = get_similar_users(user_id)

    scores = user_activity.loc[similar_users].mean()

    return scores.sort_values(ascending=False)


# -------------------------------
# Hybrid Recommendation System
# -------------------------------

def get_hybrid_scores(user_id, available_time,
                      planned_duration, preferred_activity):

    rf_scores = get_rf_scores(
        user_id,
        available_time,
        planned_duration,
        preferred_activity
    )

    knn_scores = get_knn_scores(user_id)

    hybrid = (0.4 * rf_scores) + (0.6 * knn_scores)

    return hybrid.sort_values(ascending=False)


# -------------------------------
# Workout Recommendation API
# -------------------------------

@app.get("/recommend")
def recommend_workout(
    user_id: int,
    available_time: int,
    planned_duration: int,
    preferred_activity: str,
    week_number: int
):

    user_activity = engine["user_activity"]

    # Validate preferred activity
    if preferred_activity not in user_activity.columns:
        raise HTTPException(
            status_code=400,
            detail="Invalid preferred activity"
        )

    # Validate available time and planned duration
    if available_time <= 0 or planned_duration <= 0:
        raise HTTPException(
            status_code=400,
            detail="Time must be greater than zero"
        )

    # Validate week number
    if week_number < 1 or week_number > 53:
        raise HTTPException(
            status_code=400,
            detail="Invalid week number"
        )

    # Identify user type
    workout_count = user_workout_counts.get(user_id, 0)
    user_type = classify_user(user_id)

    # Generate recommendations
    if user_type == "New User":

        scores = get_new_user_recommendations(
            preferred_activity
        )

    else:

        if user_id not in user_activity.index:
            raise HTTPException(
                status_code=404,
                detail="User ID not found"
            )

        scores = get_hybrid_scores(
            user_id,
            available_time,
            planned_duration,
            preferred_activity
        )

    # Apply weekly variety
    scores = apply_weekly_variety(
        user_id,
        week_number,
        scores
    )

    return {
        "user_id": user_id,
        "user_type": user_type,
        "total_workouts": workout_count,
        "week_number": week_number,
        "recommendations": [
            {
                "activity": activity,
                "score": round(float(score) * 100, 2)
            }
            for activity, score in scores.items()
        ]
    }
   

# -------------------------------
# Home API
# -------------------------------

@app.get("/")
def home():

    return {
        "message": "Personalized Workout Recommendation API is Running!"
    }


# -------------------------------
# Recommendation Engine Information
# -------------------------------

@app.get("/engine-info")
def engine_info():

    return {
        "available_components": list(engine.keys())
    }


# -------------------------------
# User Type API
# -------------------------------

@app.get("/user-type")
def get_user_type(user_id: int):

    return {
        "user_id": user_id,
        "total_workouts": user_workout_counts.get(user_id, 0),
        "user_type": classify_user(user_id)
    }


# -------------------------------
# Weekly History API
# -------------------------------

@app.get("/weekly-history")
def weekly_history(user_id: int, week_number: int):

    if user_id not in user_workout_counts:
        raise HTTPException(
            status_code=404,
            detail="User ID not found"
        )

    if week_number < 1 or week_number > 53:
        raise HTTPException(
            status_code=400,
            detail="Invalid week number"
        )

    activities = get_weekly_completed_activities(
        user_id, week_number
    )

    return {
        "user_id": user_id,
        "week_number": week_number,
        "completed_activities": activities
    }