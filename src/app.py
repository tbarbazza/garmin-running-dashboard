import streamlit as st, matplotlib.pyplot as plt, pandas as pd, folium
from streamlit_folium import st_folium

from database import create_connection, load_activities_dataframe
from analysis import prepare_features, weekly_stats, monthly_stats, global_statistics, pace_to_string, personal_records, predict_race_times
from visualization import plot_weekly_distance, plot_weekly_elevation, plot_weekly_heart_rate, plot_weekly_pace
from garmin_client import get_credentials, connect_to_garmin, get_activity_details
from visualization import create_activity_map

st.set_page_config(
    page_title="Garmin Running Dashboard",
    page_icon="🏃",
    layout="wide"
)

st.title("🏃 Garmin Running Dashboard")

conn = create_connection()

df = load_activities_dataframe(conn)
df = prepare_features(df)

df["activity_label"] = (
    df["date"].dt.strftime("%d/%m/%Y")
    + " - "
    + df["distance_km"].astype(str)
    + " km - "
    + df["name"]
)


st.sidebar.title("Filtres")

year_options = ["Overall"] + sorted(df["year"].unique().tolist(), reverse=True)

selected_year = st.sidebar.selectbox(
    "Période",
    options=year_options
)

if selected_year == "Overall":
    df_filtered = df.copy()

else:
    df_filtered = df[df["year"] == selected_year].copy()

    month_min = int(df_filtered["month"].min())
    month_max = int(df_filtered["month"].max())

    selected_month_range = st.sidebar.slider(
        "Mois",
        min_value=month_min,
        max_value=month_max,
        value=(month_min, month_max)
    )

    df_filtered = df_filtered[
        (df_filtered["month"] >= selected_month_range[0]) &
        (df_filtered["month"] <= selected_month_range[1])
    ]


weekly = weekly_stats(df_filtered)
monthly = monthly_stats(df_filtered)
stats = global_statistics(df_filtered)


col1, col2, col3 = st.columns(3)

col1.metric("Nombre de sorties", stats["total_runs"])
col2.metric("Distance totale", f'{stats["total_distance"]} km')
col3.metric("Allure moyenne", f'{stats["average_pace"]} min/km')


col5, col6, col7 = st.columns(3)

col5.metric("Distance moyenne", f'{stats["average_distance"]} km')
col6.metric("D+ cumulé", f'{stats["total_elevation"]} m')
col7.metric("FC moyenne", f'{stats["average_hr"]} bpm')

tab1, tab2, tab3, tab4 = st.tabs([
    "Distance",
    "Allure",
    "Fréquence cardiaque",
    "Dénivelé"
])

with tab1:
    st.subheader("Distance hebdomadaire")
    fig = plot_weekly_distance(weekly)
    st.pyplot(fig)

with tab2:
    st.subheader("Allure hebdomadaire")
    fig = plot_weekly_pace(weekly)
    st.pyplot(fig)

with tab3:
    st.subheader("Fréquence cardiaque hebdomadaire")
    fig = plot_weekly_heart_rate(weekly)
    st.pyplot(fig)

with tab4:
    st.subheader("Dénivelé positif hebdomadaire")
    fig = plot_weekly_elevation(weekly)
    st.pyplot(fig)
######################################################################################################
# Partie affichage des record overall
records = personal_records(df)

st.subheader("🏆 Records personnels")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Plus longue sortie",
    f'{records["longest_run"]["distance_km"]} km',
    records["longest_run"]["date"].strftime("%d/%m/%Y")
)

col2.metric(
    "Meilleure allure",
    f'{pace_to_string(records["fastest_run"]["pace_min_per_km"])} /km '
    f'({records["fastest_run"]["distance_km"]:.2f} km)',
    records["fastest_run"]["date"].strftime("%d/%m/%Y")
)

col3.metric(
    "Plus gros D+",
    f'{records["highest_elevation"]["elevation_gain_m"]} m',
    records["highest_elevation"]["date"].strftime("%d/%m/%Y")
)
#####################################################################################################
# Partie affichage des prédictions de course avec la formule de Riegel
predictions = predict_race_times(df)
st.subheader("🎯 Temps estimés (Reigel)")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "5 km",
    predictions["5k"]["predicted_time"]
)

col2.metric(
    "10 km",
    predictions["10k"]["predicted_time"]
)

col3.metric(
    "Semi-marathon",
    predictions["half_marathon"]["predicted_time"]
)

col4.metric(
    "Marathon",
    predictions["marathon"]["predicted_time"]
)
######################################################################################################
# Partie affichage de la carte GPS  

email, password = get_credentials()
client = connect_to_garmin(email, password)
st.subheader("🗺️ Carte GPS")

activity_options = (
    df.sort_values("date", ascending=False)
      ["activity_label"]
      .tolist()
)

selected_activity_label = st.selectbox(
    "Choisir une sortie",
    options=activity_options
)
selected_activity = df[df["activity_label"] == selected_activity_label].iloc[0]
selected_activity_id = selected_activity["activity_id"]

activity_details = get_activity_details(client, selected_activity_id)
st.write(
    f'{selected_activity["date"].strftime("%d/%m/%Y")} - '
    f'{selected_activity["name"]} - '
    f'{selected_activity["distance_km"]:.2f} km'
)

polyline = activity_details["geoPolylineDTO"]["polyline"]

gps_points = []

for point in polyline:
    gps_points.append({
        "lat": point["lat"],
        "lon": point["lon"]
    })

gps_df = pd.DataFrame(gps_points)



activity_map = create_activity_map(gps_df)

st_folium(activity_map, width=900, height=500)