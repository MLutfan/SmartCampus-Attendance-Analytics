import os
import random
import pandas as pd
from datetime import datetime, timedelta
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# 1. Setup Absolute Path (Gunakan path dari env Anda)
BASE_PATH = "/home/mlutfan/uts-bigdata/"
OUTPUT_DIR = os.path.join(BASE_PATH, "output")

# Inisialisasi Spark
spark = SparkSession.builder.appName("SmartCampusUTS").getOrCreate()

# 2. Generate Data [cite: 46]
# 100 menit, random 20-300 mahasiswa [cite: 56, 57]
gedung_list = ["Fakultas Sains dan Teknologi", "Perpustakaan", "Auditorium"]
data_rows = []
start_time = datetime.now()

for i in range(100):
    current_time = start_time + timedelta(minutes=i)
    for g in gedung_list:
        data_rows.append({
            "timestamp": current_time,
            "building": g,
            "attendance_count": random.randint(20, 300)
        })

df = spark.createDataFrame(pd.DataFrame(data_rows))

# 3. Spark Transformation [cite: 58]
# A. Total mahasiswa per gedung [cite: 60]
df_total = df.groupBy("building").agg(F.sum("attendance_count").alias("total_mahasiswa"))

# B. Tren kehadiran per 20 menit [cite: 61]
# Menggunakan window, lalu mengambil nilai start agar mudah dibaca oleh Streamlit
df_tren = df.groupBy(F.window("timestamp", "20 minutes"), "building") \
            .agg(F.avg("attendance_count").alias("avg_attendance")) \
            .select(F.col("window.start").alias("time_window"), "building", "avg_attendance") \
            .orderBy("time_window")

# C. Dataset AI berbasis jam [cite: 62]
df_ml = df.withColumn("hour", F.hour("timestamp")) \
          .select("hour", "attendance_count", "building")

# 4. Simpan ke Parquet [cite: 63]
df_total.write.mode("overwrite").parquet(os.path.join(OUTPUT_DIR, "attendance_total"))
df_tren.write.mode("overwrite").parquet(os.path.join(OUTPUT_DIR, "attendance_time"))
df_ml.write.mode("overwrite").parquet(os.path.join(OUTPUT_DIR, "ml_attendance"))

print(f"✅ Pipeline Spark Berhasil! File Parquet tersimpan di: {OUTPUT_DIR}")
spark.stop()