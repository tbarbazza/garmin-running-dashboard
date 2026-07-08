import os
from dotenv import load_dotenv
from garminconnect import Garmin

def get_credentials():
    ### Get email and password from .env
    load_dotenv()
    email = os.getenv("GARMIN_EMAIL_TB")
    password = os.getenv("GARMIN_PASSWORD_TB")

    return (email, password)


def connect_to_garmin(email, password):   
    ### Garminconnect API connection 
    client = Garmin(
        email,
        password,
    )
    client.login("~/.garminconnect")

    return client

def get_running_activities(client, nb_activities):
    ### Get the 'nb_activities' latest activities
    return client.get_activities(0, nb_activities, activitytype="running")

def clean_activities(activities):
    ### Get principal datas we need
    activities_clean = []

    for activity in activities:

        activity_data = {
                "activity_id": activity["activityId"],
                "date": activity["startTimeLocal"][:10],
                "name": activity["activityName"],
                "distance_km": round(activity["distance"]/1000, 2),
                "duration_min": round(activity["duration"]/60, 2),
                "avg_hr": activity["averageHR"],
                "max_hr": activity["maxHR"],
                "avg_speed_kmh": round(activity["averageSpeed"]*3.6,2),
                "max_speed_kmh": round(activity["maxSpeed"]*3.6,2),
                "pace_min_per_km": round((activity["duration"]/60)/(activity["distance"]/1000), 2),
                "elevation_gain_m": round(activity["elevationGain"],2),
                "elevation_loss_m": round(activity["elevationLoss"],2)
            }
        activities_clean.append(activity_data)
    return  activities_clean

def get_activity_details(client, activity_id):
    return client.get_activity_details(activity_id)

    