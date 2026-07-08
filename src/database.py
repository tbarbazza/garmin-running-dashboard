import sqlite3
import pandas as pd

def create_connection():
     return  sqlite3.connect("data/garmin.db")
    

def create_activities_table(conn):
    ### Create database
    cursor = conn.cursor()

    sql = ''' CREATE TABLE IF NOT EXISTS activities (
                activity_id INTEGER PRIMARY KEY,
                date TEXT,
                name TEXT,
                distance_km REAL,
                duration_min REAL,
                avg_hr REAL,
                max_hr REAL,
                avg_speed_kmh REAL,
                max_speed_kmh REAL,
                pace_min_per_km REAL,
                elevation_gain_m REAL,
                elevation_loss_m REAL
            );'''
    
    cursor.execute(sql)
    conn.commit()




def insert_activities(conn, activities):
    ### Insert new activities into the database
    cursor = conn.cursor()

    sql = ''' INSERT OR IGNORE INTO activities (
                activity_id,
                date,
                name,
                distance_km,
                duration_min,
                avg_hr,
                max_hr,
                avg_speed_kmh,
                max_speed_kmh,
                pace_min_per_km,
                elevation_gain_m,
                elevation_loss_m
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            '''

    for activity in activities:
        cursor.execute(
            sql, 
            (activity["activity_id"],
              activity["date"], 
              activity["name"], 
              activity["distance_km"], 
              activity["duration_min"],
              activity["avg_hr"], 
              activity["max_hr"], 
              activity["avg_speed_kmh"], 
              activity["max_speed_kmh"], 
              activity["pace_min_per_km"], 
              activity["elevation_gain_m"], 
              activity["elevation_loss_m"]))

    conn.commit()

def get_all_activities(conn):
    ### Get all activities
    cursor = conn.cursor()

    sql = """
            SELECT *
            FROM activities
            ORDER BY date DESC;
          """
    cursor.execute(sql)

    rows = cursor.fetchall()

    return rows

def load_activities_dataframe(conn):
    ### Get the database into a pandas dataframe
    sql = """
             SELECT * 
             FROM activities
             ORDER BY date DESC
          """
    
    return pd.read_sql_query(sql, conn)