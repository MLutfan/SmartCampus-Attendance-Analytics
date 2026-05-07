import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression
import os

st.set_page_config(page_title="Smart Campus Analytics", layout="wide")

# Path Output Parquet
BASE_PATH = "/home/mlutfan/uts-bigdata/output"

st.title("🎓 Smart Campus Attendance Dashboard")

# 1. Load Data
@st.cache_data
def load_data():
    t = pd.read_parquet(os.path.join(BASE_PATH, "attendance_total"))
    tm = pd.read_parquet(os.path.join(BASE_PATH, "attendance_time"))
    ml = pd.read_parquet(os.path.join(BASE_PATH, "ml_attendance"))
    return t, tm, ml

try:
    df_total, df_time, df_ml = load_data()
except Exception as e:
    st.error(f"Error membaca Parquet: {e}")
    st.stop()

# 2. Sidebar Filter Gedung [cite: 69]
st.sidebar.header("Pengaturan")
gedung_pilihan = st.sidebar.selectbox("Pilih Gedung:", df_total["building"].unique())

# Filter data
f_total = df_total[df_total["building"] == gedung_pilihan]
f_time = df_time[df_time["building"] == gedung_pilihan]
f_ml = df_ml[df_ml["building"] == gedung_pilihan]

# 3. KPI Total Mahasiswa [cite: 70]
if not f_total.empty:
    total_val = f_total["total_mahasiswa"].iloc[0]
    st.metric(label=f"Total Mahasiswa ({gedung_pilihan})", value=f"{total_val:,}")

# 4. Grafik Tren Kehadiran [cite: 71]
st.subheader("📈 Tren Kehadiran (Per 20 Menit)")
fig_tren = px.line(f_time, x="time_window", y="avg_attendance", markers=True)
st.plotly_chart(fig_tren, use_container_width=True)

# 5. Machine Learning Prediction [cite: 73]
st.subheader("🤖 Prediksi Kepadatan Kampus (Linear Regression)") 

X = f_ml[['hour']]
y = f_ml['attendance_count']

if not X.empty:
    model = LinearRegression() 
    model.fit(X, y)

    # Prediksi 24 Jam
    jam_prediksi = pd.DataFrame({'hour': range(0, 24)})
    jam_prediksi['prediksi_jumlah'] = model.predict(jam_prediksi)

    # Plot Hasil Aktual vs Prediksi 
    fig_pred = px.scatter(f_ml, x="hour", y="attendance_count", title="Data Aktual vs Garis Prediksi")
    fig_pred.add_traces(px.line(jam_prediksi, x="hour", y="prediksi_jumlah").data[0])
    
    st.plotly_chart(fig_pred, use_container_width=True)