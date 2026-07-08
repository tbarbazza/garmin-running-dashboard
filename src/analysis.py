import pandas as pd
### some functions which gives some statistics
def total_runs(df):
    return len(df)

def total_distance(df):
    return df['distance_km'].sum()

def average_distance(df):
    return df['distance_km'].mean()

def average_pace(df):
    return df["pace_min_per_km"].mean()

def average_heart_rate(df):
    return df['avg_hr'].mean()

def longest_run(df):
    return df['distance_km'].max()

def fastest_run(df):
    return df['avg_speed_kmh'].max()

def total_elevation(df):
    return df['elevation_gain_m'].sum()

def total_duration(df):
    return df['duration_min'].sum()


def pace_to_string(pace):
    ### Just a display function
    minutes = int(pace)
    seconds = round((pace - minutes) * 60)

    if seconds == 60:
        minutes += 1
        seconds = 0

    return f"{minutes}:{seconds:02d}"

def prepare_features(df):
    ### Add labels to the dataframe
    df = df.copy()

    df["date"] = pd.to_datetime(df["date"])

    # Calendrier ISO (pour les analyses hebdomadaires)
    iso_calendar = df["date"].dt.isocalendar()
    df["iso_year"] = iso_calendar.year
    df["week"] = iso_calendar.week

    # Calendrier civil (pour les analyses mensuelles)
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["weekday"] = df["date"].dt.dayofweek

    # Labels
    df["week_label"] = (
        df["iso_year"].astype(str)
        + "-W"
        + df["week"].astype(str).str.zfill(2)
    )

    df["month_label"] = (
        df["year"].astype(str)
        + "-"
        + df["month"].astype(str).str.zfill(2)
    )

    return df

def weekly_stats(df):
    ### Get stats for all week separetly
    df = df.copy()

    weekly = df.groupby(['iso_year', 'year', 'week_label']).agg({
        "distance_km" : "sum",
        "avg_hr" : "mean",
        "duration_min" : "sum",
        "activity_id" : "count",
        "elevation_gain_m": "sum",
        "pace_min_per_km": "mean"
    }).reset_index().rename(columns={ "activity_id": "runs"})

    return weekly

def monthly_stats(df):
    ### Same the previous but for months
    df = df.copy()

    monthly = df.groupby(['year', 'month_label']).agg({
        "distance_km" : "sum",
        "avg_hr" : "mean",
        "duration_min" : "sum",
        "activity_id" : "count",
        "elevation_gain_m": "sum",
        "pace_min_per_km": "mean"
    }).reset_index().rename(columns={ "activity_id": "runs"})

    return monthly

def global_statistics(df):
    ### Get global stats on all the activities
    stats = {
        "total_runs" : len(df),
        "total_distance" : round(float(df["distance_km"].sum()),2),
        "average_distance" : round(float(df["distance_km"].mean()),2),
        "average_hr" : round(float(df["avg_hr"].mean()),2),
        "total_elevation" : round(float(df["elevation_gain_m"].sum()),2),
        "average_pace": pace_to_string(df["pace_min_per_km"].mean()),
        "fastest_pace": pace_to_string(df["pace_min_per_km"].min()),
        "longest_run" : round(float(df["distance_km"].max()),2)
    }
    return stats

def personal_records(df):
    ### Gives overall records
    records = {
        "longest_run": df.loc[df["distance_km"].idxmax()],
        "fastest_run": df.loc[df["pace_min_per_km"].idxmin()],
        "highest_elevation": df.loc[df["elevation_gain_m"].idxmax()],
        "highest_hr": df.loc[df["max_hr"].idxmax()],
        "longest_duration": df.loc[df["duration_min"].idxmax()],
    }

    return records

def duration_to_string(duration_min):
    ### Just a display function 
    total_seconds = round(duration_min * 60)

    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    if hours > 0:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    else:
        return f"{minutes}:{seconds:02d}"
    

def predict_race_times(df, recent_runs=20, min_distance_km=5):
    ### Get predictions via Reigel formula 
    recent_df = (
        df.sort_values("date", ascending=False)
          .head(recent_runs)
    )

    reference_df = recent_df[recent_df["distance_km"] >= min_distance_km]

    if reference_df.empty:
        return None

    best_idx = reference_df["pace_min_per_km"].idxmin()
    reference_run = reference_df.loc[best_idx]

    reference_distance = reference_run["distance_km"]
    reference_time = reference_run["duration_min"]

    target_distances = {
        "5k": 5,
        "10k": 10,
        "half_marathon": 21.0975,
        "marathon" : 42.125,
    }

    predictions = {}

    for race_name, target_distance in target_distances.items():
        predicted_time = reference_time * (target_distance / reference_distance) ** 1.06

        predictions[race_name] = {
            "distance_km": target_distance,
            "predicted_time_min": round(predicted_time, 2),
            "predicted_time": duration_to_string(predicted_time)
        }
    return predictions