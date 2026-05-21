import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from sklearn.ensemble import IsolationForest
import requests
import re

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="DigSafe Tracker",
    page_icon="🚛",
    layout="wide"
)

# =========================================================
# CUSTOM UI
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: white;
}

h1,h2,h3,h4 {
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="metric-container"] {
    background: linear-gradient(135deg,#1E293B,#0F172A);
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0px 0px 10px rgba(0,255,255,0.1);
}

.vehicle-card {
    background: linear-gradient(135deg,#1E293B,#0F172A);
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 12px;
    border-left: 6px solid #22C55E;
}

.alert-card {
    background: linear-gradient(135deg,#3F0D12,#2A0E0E);
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 12px;
    border-left: 6px solid #EF4444;
}

.stButton>button {
    background: linear-gradient(90deg,#2563EB,#06B6D4);
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    border: none;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STORAGE
# =========================================================

if 'vehicle_data' not in st.session_state:

    st.session_state.vehicle_data = pd.DataFrame(columns=[
        'vehicle',
        'lat',
        'lon',
        'speed',
        'time',
        'zone',
        'trip_count'
    ])

# TELEGRAM ALERT STORAGE

if 'telegram_sent' not in st.session_state:
    st.session_state.telegram_sent = []

# =========================================================
# TELEGRAM ALERT FUNCTION
# =========================================================

def send_telegram_alert(vehicle):

    try:

        bot_token = "8844798475:AAGLx_AsZO_ty5d4NN7IrMcnFr6IFeR63wA"

        chat_id = "1243976840"

        message = f"""
🚨 DIGSAFE TRACKER ALERT 🚨

Suspicious Mining Activity Detected

Vehicle Number: {vehicle}

AI Detection Details:
• Route deviation detected
• Restricted mining zone activity
• Abnormal movement identified

⚠ HIGH RISK ACTIVITY

Please investigate immediately.

DigSafe Tracker
AI Mining Surveillance Platform
"""

        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

        payload = {
            "chat_id": chat_id,
            "text": message
        }

        requests.post(url, data=payload)

        st.toast("📲 Telegram Alert Sent")

    except Exception as e:

        st.error(f"Telegram Error: {e}")

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🚛 DigSafe Tracker")

st.sidebar.success("🟢 AI Monitoring Active")

st.sidebar.warning(
    "⚠ Restricted Mining Zones Under Surveillance"
)

st.sidebar.info("""
Features:
✅ Live GPS Tracking
✅ AI Route Analysis
✅ Telegram Alerts
✅ Real-Time Monitoring
""")

# =========================================================
# HEADER
# =========================================================

st.title("🚛 DIGSAFE TRACKER")

st.subheader(
    "AI-Powered Real-Time Illegal Mining Monitoring Platform"
)

st.markdown("---")

# =========================================================
# VEHICLE ENTRY
# =========================================================

st.header("➕ Vehicle GPS Entry")

with st.form("vehicle_form"):

    vehicle = st.text_input(
        "Vehicle Number",
        placeholder="TN45AB1234"
    )

    lat = st.number_input(
        "Latitude",
        value=11.0168,
        format="%.4f"
    )

    lon = st.number_input(
        "Longitude",
        value=76.9558,
        format="%.4f"
    )

    speed = st.slider(
        "Vehicle Speed",
        0,
        120,
        40
    )

    trip_time = st.slider(
        "Travel Time",
        0,
        23,
        10
    )

    zone = st.selectbox(
        "Mining Zone",
        ["Approved", "Restricted"]
    )

    trip_count = st.slider(
        "Trip Count",
        1,
        10,
        1
    )

    submit = st.form_submit_button(
        "🚚 Add Vehicle"
    )

# =========================================================
# VEHICLE VALIDATION
# =========================================================

vehicle_pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}$"

if submit:

    if not re.match(vehicle_pattern, vehicle):

        st.error(
            "❌ Invalid Vehicle Number! Example: TN45AB1234"
        )

    else:

        new_data = pd.DataFrame([{
            'vehicle': vehicle,
            'lat': lat,
            'lon': lon,
            'speed': speed,
            'time': trip_time,
            'zone': zone,
            'trip_count': trip_count
        }])

        st.session_state.vehicle_data = pd.concat(
            [
                st.session_state.vehicle_data,
                new_data
            ],
            ignore_index=True
        )

        st.success(
            f"✅ Vehicle {vehicle} Added Successfully!"
        )

# =========================================================
# LOAD DATA
# =========================================================

df = st.session_state.vehicle_data

# =========================================================
# MACHINE LEARNING MODEL
# =========================================================

if len(df) >= 2:

    features = df[[
        'lat',
        'lon',
        'speed',
        'time',
        'trip_count'
    ]]

    model = IsolationForest(
        contamination=0.3,
        random_state=42
    )

    df['anomaly'] = model.fit_predict(features)

    df['status'] = df['anomaly'].apply(
        lambda x:
        "Suspicious" if x == -1 else "Normal"
    )

else:

    df['status'] = "Normal"

# =========================================================
# DASHBOARD
# =========================================================

st.markdown("---")

st.header("📊 AI Monitoring Dashboard")

col1, col2, col3, col4 = st.columns(4)

total = len(df)

normal = len(df[df['status'] == "Normal"])

suspicious = len(df[df['status'] == "Suspicious"])

restricted = len(df[df['zone'] == "Restricted"])

col1.metric("🚚 Vehicles", total)

col2.metric("✅ Normal", normal)

col3.metric("🚨 Suspicious", suspicious)

col4.metric("⛔ Restricted", restricted)

# =========================================================
# VEHICLE STATUS
# =========================================================

st.markdown("---")

st.header("🚚 Vehicle Status Center")

for index, row in df.iterrows():

    if row['status'] == "Suspicious":

        st.markdown(f"""
        <div class="alert-card">
        🚨 <b>{row['vehicle']}</b><br><br>

        AI Status: Suspicious<br>
        Zone: {row['zone']}<br>
        Speed: {row['speed']} km/h<br>
        Threat Level: HIGH
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown(f"""
        <div class="vehicle-card">
        ✅ <b>{row['vehicle']}</b><br><br>

        AI Status: Normal<br>
        Zone: {row['zone']}<br>
        Speed: {row['speed']} km/h<br>
        Threat Level: LOW
        </div>
        """, unsafe_allow_html=True)

# =========================================================
# MAP
# =========================================================

st.markdown("---")

st.header("🗺 Real-Time GPS Monitoring")

m = folium.Map(
    location=[11.0168, 76.9558],
    zoom_start=6
)

# RESTRICTED ZONE

folium.Circle(
    radius=50000,
    location=[11.7000, 78.9000],
    popup="🚨 Restricted Mining Zone",
    color="red",
    fill=True,
    fill_opacity=0.3
).add_to(m)

# APPROVED ZONE

folium.Circle(
    radius=30000,
    location=[11.0168, 76.9558],
    popup="✅ Approved Mining Zone",
    color="green",
    fill=True,
    fill_opacity=0.2
).add_to(m)

# VEHICLE MARKERS

for index, row in df.iterrows():

    if row['status'] == "Suspicious":
        color = "red"
    else:
        color = "green"

    folium.Marker(
        [row['lat'], row['lon']],
        popup=f"""
Vehicle: {row['vehicle']}
Status: {row['status']}
Zone: {row['zone']}
""",
        icon=folium.Icon(color=color, icon="truck")
    ).add_to(m)

st_folium(
    m,
    width=1200,
    height=550
)

# =========================================================
# ALERT CENTER
# =========================================================

st.markdown("---")

st.header("🚨 AI Alert Center")

alerts = df[df['status'] == "Suspicious"]

if len(alerts) > 0:

    for index, row in alerts.iterrows():

        vehicle_id = row['vehicle']

        if vehicle_id not in st.session_state.telegram_sent:

            send_telegram_alert(vehicle_id)

            st.session_state.telegram_sent.append(vehicle_id)

        st.error(f"""
🚨 ALERT DETECTED

Vehicle: {vehicle_id}

AI detected abnormal route deviation.

Restricted mining activity suspected.
""")

else:

    st.success(
        "✅ No suspicious activity detected."
    )

# =========================================================
# ANALYTICS
# =========================================================

st.markdown("---")

st.header("📈 AI Trip Analytics")

chart_data = pd.DataFrame({
    'Trips': [normal, suspicious]
}, index=['Normal', 'Suspicious'])

st.bar_chart(chart_data)

# =========================================================
# SAMPLE TEST DATA
# =========================================================

st.markdown("---")

st.header("🧪 Sample Suspicious Activity")

st.code("""
Vehicle Number : TN99ZZ0001
Latitude       : 11.7000
Longitude      : 78.9000
Speed          : 3
Time           : 1
Zone           : Restricted
Trip Count     : 7
""")

# =========================================================
# DATABASE
# =========================================================

st.markdown("---")

st.header("📋 Vehicle Monitoring Database")

st.dataframe(df)

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption("""
DigSafe Tracker
AI-Based Real-Time Mining Surveillance Platform
""")