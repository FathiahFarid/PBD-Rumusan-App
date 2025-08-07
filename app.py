import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tajuk aplikasi
st.title("Aplikasi Rumusan Perekodan PBD Sekolah")

# Muat naik fail CSV/Excel
uploaded_file = st.file_uploader("Muat naik fail rekod PBD (CSV atau Excel)", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Baca data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Data Asal")
    st.dataframe(df)

    # Pastikan kolum yang diperlukan wujud
    required_columns = {"Tahun", "Kelas", "Subjek", "TP1", "TP2", "TP3", "TP4", "TP5", "TP6"}
    if not required_columns.issubset(df.columns):
        st.error("Data tidak lengkap. Pastikan kolum berikut ada: Tahun, Kelas, Subjek, TP1-TP6")
    else:
        # Jumlah murid capai TP1–TP6
        df["Jumlah Murid"] = df[["TP1", "TP2", "TP3", "TP4", "TP5", "TP6"]].sum(axis=1)

        # Rumusan per subjek
        st.subheader("Rumusan Mengikut Subjek")
        subjek_group = df.groupby("Subjek")["TP1", "TP2", "TP3", "TP4", "TP5", "TP6"].sum()
        st.dataframe(subjek_group)

        # Carta Pai – Peratus TP secara keseluruhan
        st.subheader("Carta Pai Peratusan TP (Keseluruhan)")
        total_tp = df[["TP1", "TP2", "TP3", "TP4", "TP5", "TP6"]].sum()
        total_tp_percent = total_tp / total_tp.sum() * 100

        fig, ax = plt.subplots()
        ax.pie(total_tp_percent, labels=total_tp_percent.index, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')
        st.pyplot(fig)

        # Jadual Peratusan Setiap Subjek
        st.subheader("Peratusan TP Mengikut Subjek")
        percent_by_subject = subjek_group.div(subjek_group.sum(axis=1), axis=0) * 100
        st.dataframe(percent_by_subject.round(2))

else:
    st.info("Sila muat naik fail rekod PBD dalam format CSV atau Excel untuk melihat analisis.")