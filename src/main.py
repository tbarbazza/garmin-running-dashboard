from garmin_client import (
    get_credentials, 
    connect_to_garmin, 
    get_running_activities, 
    clean_activities)

from database import (
    create_connection, 
    create_activities_table, 
    insert_activities, 
    load_activities_dataframe)

from analysis import (
    prepare_features, 
    weekly_stats, 
    monthly_stats,
    global_statistics)

from visualization import (
    plot_weekly_distance,
    plot_weekly_pace,
    plot_weekly_heart_rate,
    plot_weekly_runs,
    plot_weekly_elevation,
    plot_monthly_distance)

NB_ACTIVITIES = 100

### Partie recuperation de données
def sync_garmin_data():
    email, password = get_credentials()
    client = connect_to_garmin(email, password)

    activities = get_running_activities(client, NB_ACTIVITIES)
    dict_activities = clean_activities(activities)

    return dict_activities

def update_database(activities):
    conn = create_connection()

    create_activities_table(conn)
    insert_activities(conn, activities)

    return conn

def run_analysis(conn):

    df = load_activities_dataframe(conn)
    df = prepare_features(df)
    weekly = weekly_stats(df)
    monthly = monthly_stats(df)
    stats = global_statistics(df)

def main():
    activities = sync_garmin_data()

    conn = update_database(activities)

    run_analysis(conn)

    conn.close()

if __name__ == "__main__":
    main()



