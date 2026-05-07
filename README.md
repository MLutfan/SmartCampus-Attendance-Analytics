# UTS Teknologi Big Data - Smart Campus Attendance Analytics
**Nama:** Muhammad Lutfan
**NIM:** 230104040129
**Kelas:** TI23B

## Deskripsi Proyek
Proyek ini adalah implementasi Big Data Pipeline untuk menganalisis kepadatan mahasiswa di kampus menggunakan PySpark, Parquet, Machine Learning (Linear Regression), dan Streamlit.

## Struktur File
- `spark_processing.py`: Script untuk generate data dan transformasi menggunakan PySpark.
- `app.py`: Script untuk dashboard Streamlit dan prediksi Machine Learning.
- `output/`: Folder berisi file Parquet hasil pemrosesan.

## Analisis
Berdasarkan hasil pemrosesan data menggunakan PySpark dan pemodelan Linear Regression, kita dapat melihat pola kepadatan mahasiswa di berbagai gedung (Fakultas Sains dan Teknologi, Perpustakaan, dan Auditorium).

Karena data digenerasi secara acak (random 20-300 mahasiswa per menit), garis regresi linier memetakan tren rata-rata (apakah cenderung naik, turun, atau stabil) seiring berjalannya waktu (jam). Pada implementasi dunia nyata, model Linear Regression ini dapat digunakan oleh pihak kampus untuk memprediksi pada jam berapa sebuah gedung akan mencapai kapasitas maksimalnya, sehingga kampus dapat mengoptimalkan alokasi fasilitas, jadwal kelas, atau penggunaan daya listrik.