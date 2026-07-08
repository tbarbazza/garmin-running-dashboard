import matplotlib.pyplot as plt, folium
### Some functions to display charts with matplotlib
def plot_weekly_distance(weekly_df):
    fig, ax = plt.subplots()
    ax.plot(weekly_df['week_label'], weekly_df['distance_km'])
    ax.set_xlabel('Semaine')
    ax.set_ylabel('Distance (km)')
    ax.tick_params(axis="x", rotation=90)
    return fig


def plot_weekly_pace(weekly_df):
    fig, ax = plt.subplots()
    ax.plot(weekly_df['week_label'], weekly_df['pace_min_per_km'])
    ax.set_xlabel('Semaine')
    ax.set_ylabel('Allure (min/km)')
    ax.tick_params(axis="x", rotation=90)
    return fig

def plot_weekly_heart_rate(weekly_df):
    fig, ax = plt.subplots()
    ax.plot(weekly_df['week_label'], weekly_df['avg_hr'])
    ax.set_xlabel('Semaine')
    ax.set_ylabel('Fréquence cardique')
    ax.tick_params(axis="x", rotation=90)
    return fig

def plot_weekly_runs(weekly_df):
    fig, ax = plt.subplots()
    ax.plot(weekly_df['week_label'], weekly_df['runs'])
    ax.set_xlabel('Semaine')
    ax.set_ylabel('Nombre de sorties')
    ax.tick_params(axis="x", rotation=90)
    return fig

def plot_weekly_elevation(weekly_df):
    fig, ax = plt.subplots()
    ax.plot(weekly_df['week_label'], weekly_df['elevation_gain_m'])
    ax.set_xlabel('Semaine')
    ax.set_ylabel('D+ (m)')
    ax.tick_params(axis="x", rotation=90)
    return fig

def plot_monthly_distance(monthly_df):
    fig, ax = plt.subplots()
    ax.plot(monthly_df['month_label'], monthly_df['distance_km'])
    ax.set_xlabel('Mois')
    ax.set_ylabel('Distance (km)')
    ax.tick_params(axis="x", rotation=90)
    return fig

def create_activity_map(gps_df):
    ### Create map from GPS datas
    coordinates = gps_df[["lat", "lon"]].values.tolist()

    center_lat = gps_df["lat"].mean()
    center_lon = gps_df["lon"].mean()

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=14
    )

    folium.PolyLine(
        locations=coordinates,
        weight=3,
        opacity=0.8
    ).add_to(m)

    folium.Marker(
        location=coordinates[0],
        tooltip="Départ"
    ).add_to(m)

    folium.Marker(
        location=coordinates[-1],
        tooltip="Arrivée"
    ).add_to(m)

    return m