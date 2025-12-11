# import library
import streamlit as st
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import pandas as pd

# dataset utama
suhu = [20, 22, 24, 26, 28, 30, 32, 34, 36]
penjualan = [50, 60, 70, 90, 100, 110, 130, 150, 180]

# dataset tambahan
penjualan_weekdays = [50, 60, 70, 80, 90, 100, 110, 120, 130]
penjualan_weekend = [60, 70, 80, 100, 110, 120, 140, 160, 200]

# ----- Data dummy untuk analisis -----
data = {
    'Suhu': suhu,
    'Penjualan_Cokelat': [40, 45, 50, 55, 65, 68, 70, 75, 80],
    'Penjualan_Vanila': [70, 78, 80, 78, 72, 70, 82, 85, 81],
    'Penjualan_Stroberi': [58, 55, 52, 65, 68, 60, 68, 70, 73],
    'Kelembapan': [60, 65, 70, 75, 80, 85, 90, 95, 100]
}

df = pd.DataFrame(data)

# Layout
st.title("Visualisasi Scatter Plot Penjualan Es Krim")
st.sidebar.header("Pengaturan Visualisasi")

option = st.sidebar.selectbox(
    "Pilih contoh scatter plot:",
    [
        "Basic Scatter Plot",
        "Kustomisasi Scatter Plot",
        "Multiple Scatter Plot",
        "Analisis Scatter Plot",
        "Analisis Penjualan",
        "3D Scatter Plot"
    ]
)

# identitas
st.caption("**Praktikum 5 - Matplotlib Scatter Plot**")
st.write("**Kelompok 19**")
st.markdown("""
1. **Muhammad Saputra Adi Firmansyah - 0110222105**
2. **Dewi Nurainani - 0110122122**
3. **Muhammad Daffa Shafwan - 0110222275**
""")


# 1. Basic Scatter Plot
def basic_scatter():
    st.subheader("1. Basic Scatter Plot")

    fig, ax = plt.subplots()
    ax.scatter(suhu, penjualan)

    ax.set_title("Hubungan Penjualan Es Krim dengan Suhu")
    ax.set_xlabel("Suhu")
    ax.set_ylabel("Penjualan Es Krim")

    st.pyplot(fig)


# 2. Kustomisasi Scatter Plot
def custom_scatter():
    st.subheader("2. Kustomisasi Scatter Plot")

    fig, ax = plt.subplots()
    ax.scatter(suhu, penjualan, color='orange', edgecolors='black')

    ax.set_title("Kustomisasi Scatter Plot")
    ax.set_xlabel("Suhu")
    ax.set_ylabel("Penjualan Es Krim")
    ax.grid(True)
    ax.legend(["Penjualan"])

    st.pyplot(fig)


# 3. Multiple Scatter Plot
def multiple_scatter():
    st.subheader("3. Multiple Scatter Plot")

    fig, ax = plt.subplots()
    ax.scatter(suhu, penjualan_weekdays, color="green", label="Hari Kerja", s=40)
    ax.scatter(suhu, penjualan_weekend, color="purple", label="Akhir Pekan", s=40)

    ax.set_title("Multiple Scatter Plot")
    ax.set_xlabel("Suhu")
    ax.set_ylabel("Penjualan Es Krim")
    ax.grid(True)
    ax.legend()

    st.pyplot(fig)


# 4. Analisis Scatter Plot
def scatter_3_variabel():
    st.subheader("4. Analisis Scatter Plot (3 Variabel)")

    jenis_eskrim = st.selectbox(
        "Pilih Jenis Es Krim",
        ["Cokelat", "Vanila", "Stroberi"]
    )

    if jenis_eskrim == 'Cokelat':
        penjualan_jenis = df['Penjualan_Cokelat']
    elif jenis_eskrim == 'Vanila':
        penjualan_jenis = df['Penjualan_Vanila']
    else:
        penjualan_jenis = df['Penjualan_Stroberi']

    fig, ax = plt.subplots()
    scatter = ax.scatter(
        df['Suhu'],
        penjualan_jenis,
        c=df['Kelembapan'],
        s=100,
        cmap='coolwarm',
        alpha=0.8
    )

    ax.set_title(f"Hubungan Penjualan {jenis_eskrim}")
    ax.set_xlabel("Suhu")
    ax.set_ylabel(f"Penjualan Es Krim {jenis_eskrim}")

    fig.colorbar(scatter, label="Kelembapan (%)")
    st.pyplot(fig)

    st.write(
        f"Grafik menunjukkan hubungan antara suhu, kelembapan, "
        f"dan penjualan es krim jenis **{jenis_eskrim}**."
    )


# 5. Analisis Penjualan (versi lengkap)
def analisis_penjualan():

    data = {
        'Suhu': suhu,
        'Penjualan_Cokelat': [50, 60, 70, 80, 90, 100, 120, 130, 140],
        'Penjualan_Vanila': [40, 55, 65, 75, 90, 100, 120, 130, 150],
        'Penjualan_Stroberi': [30, 45, 60, 70, 85, 95, 110, 120, 140],
        'Kelembapan': [60, 65, 70, 75, 80, 85, 90, 95, 100]
    }

    df2 = pd.DataFrame(data)

    st.subheader("5. Analisis Penjualan Es Krim Berdasarkan Suhu")

    jenis_eskrim = st.selectbox(
        "Pilih Jenis Es Krim:",
        ['Cokelat', 'Vanila', 'Stroberi']
    )

    if jenis_eskrim == 'Cokelat':
        penjualan = df2['Penjualan_Cokelat']
    elif jenis_eskrim == 'Vanila':
        penjualan = df2['Penjualan_Vanila']
    else:
        penjualan = df2['Penjualan_Stroberi']

    st.dataframe(df2)

    fig, ax = plt.subplots()
    scatter = ax.scatter(
        df2['Suhu'], penjualan,
    )