"""
=======================================================================
DASHBOARD INTERAKTIF - STUDENT PERFORMANCE ANALYTICS
Tahap 3: Pengembangan Dashboard (Streamlit)
=======================================================================
Storyline: "Kebiasaan belajar (jam belajar, bimbingan, manajemen kecemasan
ujian) adalah penentu utama keberhasilan akademik mahasiswa - bukan latar
belakang ekonomi atau pekerjaan sampingan."
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------------------------------------------
# KONFIGURASI HALAMAN
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="Student Performance Analytics Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

GRADE_ORDER = ["A", "B", "C", "D", "Fail"]
GRADE_COLORS = {"A": "#2E74B5", "B": "#5B9BD5", "C": "#9DC3E6", "D": "#FFC000", "Fail": "#C00000"}
INCOME_ORDER = ["Low", "Middle", "High"]

# ----------------------------------------------------------------------
# LOAD DATA (cached)
# ----------------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data_clean_merged.csv")
    df["Grade"] = pd.Categorical(df["Grade"], categories=GRADE_ORDER, ordered=True)
    df["Family_Income_Level"] = pd.Categorical(df["Family_Income_Level"], categories=INCOME_ORDER, ordered=True)
    df["Stress_Category"] = pd.cut(
        df["Stress_Level"], bins=[0, 3.5, 6.5, 10], labels=["Rendah", "Sedang", "Tinggi"]
    )
    return df

df_full = load_data()

# ----------------------------------------------------------------------
# SIDEBAR - FILTER
# ----------------------------------------------------------------------
st.sidebar.title("🎛️ Filter Data")
st.sidebar.markdown("Gunakan filter berikut untuk mengeksplorasi data secara interaktif.")

gender_options = sorted(df_full["Gender"].unique().tolist())
sel_gender = st.sidebar.multiselect("Gender", gender_options, default=gender_options)

income_options = INCOME_ORDER
sel_income = st.sidebar.multiselect("Tingkat Pendapatan Keluarga", income_options, default=income_options)

study_options = sorted(df_full["Study_Method"].unique().tolist())
sel_study = st.sidebar.multiselect("Metode Belajar", study_options, default=study_options)

parttime_options = sorted(df_full["Part_Time_Job"].unique().tolist())
sel_parttime = st.sidebar.multiselect("Status Part-Time Job", parttime_options, default=parttime_options)

hours_min, hours_max = float(df_full["Hours_Studied"].min()), float(df_full["Hours_Studied"].max())
sel_hours = st.sidebar.slider("Rentang Jam Belajar per Hari", hours_min, hours_max, (hours_min, hours_max))

grade_options = GRADE_ORDER
sel_grade = st.sidebar.multiselect("Grade", grade_options, default=grade_options)

st.sidebar.markdown("---")
st.sidebar.caption("Dashboard ini dikembangkan sebagai bagian dari Tugas Besar Visualisasi Data — Tahap 3 (Pengembangan Dashboard Interaktif).")
st.sidebar.caption("Disusun oleh: Ringga Rianza, Tanjung Permata Cahyo Evaldo, Farrel Fairuz Iskandar")

# Apply filters
df = df_full[
    (df_full["Gender"].isin(sel_gender))
    & (df_full["Family_Income_Level"].isin(sel_income))
    & (df_full["Study_Method"].isin(sel_study))
    & (df_full["Part_Time_Job"].isin(sel_parttime))
    & (df_full["Hours_Studied"].between(sel_hours[0], sel_hours[1]))
    & (df_full["Grade"].isin(sel_grade))
].copy()

# ----------------------------------------------------------------------
# HEADER
# ----------------------------------------------------------------------
st.title("🎓 Student Performance Analytics Dashboard")
st.markdown(
    "**Storyline:** Kebiasaan belajar (jam belajar, bimbingan tambahan, dan manajemen kecemasan ujian) "
    "adalah penentu utama keberhasilan akademik mahasiswa — bukan latar belakang ekonomi atau pekerjaan sampingan."
)

if len(df) == 0:
    st.warning("⚠️ Tidak ada data yang cocok dengan filter yang dipilih. Silakan ubah filter di sidebar.")
    st.stop()

st.caption(f"Menampilkan **{len(df):,}** dari **{len(df_full):,}** total mahasiswa berdasarkan filter aktif.")

# ----------------------------------------------------------------------
# KPI CARDS
# ----------------------------------------------------------------------
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Rata-rata Final Score", f"{df['Final_Score'].mean():.1f}")
col2.metric("Rata-rata Jam Belajar", f"{df['Hours_Studied'].mean():.2f} jam")
col3.metric("Rata-rata Kehadiran", f"{df['Attendance'].mean():.1f}%")
col4.metric("Grade A", f"{(df['Grade']=='A').sum():,} ({(df['Grade']=='A').mean()*100:.1f}%)")
col5.metric("Rata-rata Anxiety Score", f"{df['Exam_Anxiety_Score'].mean():.2f}")

st.markdown("---")

# ----------------------------------------------------------------------
# TABS
# ----------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🔍 Hubungan Antar Variabel", "👥 Perbandingan Kelompok", "📋 Data Mentah"])

# ===== TAB 1: OVERVIEW =====
with tab1:
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Distribusi Final Score")
        fig = px.histogram(
            df, x="Final_Score", nbins=30, color_discrete_sequence=["#2E74B5"],
            marginal="box",
        )
        fig.add_vline(x=df["Final_Score"].mean(), line_dash="dash", line_color="red",
                       annotation_text=f"Mean={df['Final_Score'].mean():.1f}")
        fig.update_layout(height=400, bargap=0.05)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("Distribusi Grade")
        grade_counts = df["Grade"].value_counts().reindex(GRADE_ORDER).fillna(0)
        fig = px.bar(
            x=grade_counts.index, y=grade_counts.values,
            color=grade_counts.index, color_discrete_map=GRADE_COLORS,
            labels={"x": "Grade", "y": "Jumlah Mahasiswa"},
            text=grade_counts.values,
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Distribusi Jam Belajar Harian")
        fig = px.histogram(df, x="Hours_Studied", nbins=30, color_discrete_sequence=["#4C956C"])
        fig.update_layout(height=380, bargap=0.05)
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        st.subheader("Distribusi Metode Belajar")
        sm_counts = df["Study_Method"].value_counts()
        fig = px.pie(values=sm_counts.values, names=sm_counts.index, hole=0.4,
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 2: HUBUNGAN ANTAR VARIABEL =====
with tab2:
    c1, c2 = st.columns([3, 2])

    with c1:
        st.subheader("Hubungan Jam Belajar vs Final Score")
        corr = df["Hours_Studied"].corr(df["Final_Score"])
        fig = px.scatter(
            df, x="Hours_Studied", y="Final_Score", color="Grade",
            color_discrete_map=GRADE_COLORS, opacity=0.5,
            trendline="ols", trendline_scope="overall",
            labels={"Hours_Studied": "Jam Belajar per Hari", "Final_Score": "Final Score"},
        )
        fig.update_layout(height=450, title=f"Korelasi: r = {corr:.2f}")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("Heatmap Korelasi")
        numeric_cols = ["Hours_Studied", "Attendance", "Sleep_Hours", "Stress_Level",
                         "Screen_Time", "Previous_GPA", "Tutoring_Sessions_Per_Week",
                         "Exam_Anxiety_Score", "Final_Score"]
        corr_matrix = df[numeric_cols].corr().round(2)
        fig = px.imshow(
            corr_matrix, text_auto=True, color_continuous_scale="RdBu_r",
            zmin=-1, zmax=1, aspect="auto",
        )
        fig.update_layout(height=450)
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Exam Anxiety Score vs Final Score")
        corr2 = df["Exam_Anxiety_Score"].corr(df["Final_Score"])
        fig = px.scatter(
            df, x="Exam_Anxiety_Score", y="Final_Score", color="Grade",
            color_discrete_map=GRADE_COLORS, opacity=0.5,
            trendline="ols", trendline_scope="overall",
        )
        fig.update_layout(height=400, title=f"Korelasi: r = {corr2:.2f}")
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        st.subheader("Sesi Bimbingan vs Final Score")
        tutor_avg = df.groupby("Tutoring_Sessions_Per_Week")["Final_Score"].mean().reset_index()
        fig = px.line(tutor_avg, x="Tutoring_Sessions_Per_Week", y="Final_Score", markers=True,
                      color_discrete_sequence=["#2E74B5"])
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 3: PERBANDINGAN KELOMPOK =====
with tab3:
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Final Score per Grade")
        fig = px.box(df, x="Grade", y="Final_Score", color="Grade",
                     color_discrete_map=GRADE_COLORS, category_orders={"Grade": GRADE_ORDER})
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("Rata-rata Final Score per Tingkat Pendapatan Keluarga")
        income_avg = df.groupby("Family_Income_Level", observed=True)["Final_Score"].mean().reindex(INCOME_ORDER)
        fig = px.bar(x=income_avg.index, y=income_avg.values,
                     labels={"x": "Family Income Level", "y": "Rata-rata Final Score"},
                     color_discrete_sequence=["#2E74B5"], text=income_avg.values.round(1))
        fig.update_traces(textposition="outside")
        fig.update_layout(height=420, yaxis_range=[0, 100])
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Proporsi Grade Berdasarkan Status Part-Time Job")
        ct = pd.crosstab(df["Part_Time_Job"], df["Grade"], normalize="index")[GRADE_ORDER] * 100
        fig = go.Figure()
        for grade in GRADE_ORDER:
            fig.add_trace(go.Bar(name=grade, x=ct.index, y=ct[grade], marker_color=GRADE_COLORS[grade]))
        fig.update_layout(barmode="stack", height=420, yaxis_title="Persentase (%)", xaxis_title="Memiliki Part-Time Job?")
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        st.subheader("Jam Tidur Berdasarkan Tingkat Stres")
        fig = px.box(df, x="Stress_Category", y="Sleep_Hours", color="Stress_Category",
                     category_orders={"Stress_Category": ["Rendah", "Sedang", "Tinggi"]},
                     color_discrete_sequence=["#9DC3E6", "#5B9BD5", "#2E74B5"])
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 4: DATA MENTAH =====
with tab4:
    st.subheader("Tabel Data (sesuai filter aktif)")
    st.dataframe(df.drop(columns=["Stress_Category"]), use_container_width=True, height=500)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download data terfilter (CSV)",
        data=csv,
        file_name="student_performance_filtered.csv",
        mime="text/csv",
    )

# ----------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------
st.markdown("---")
st.caption("Dataset: Student Performance Analytics (8.000 mahasiswa, 19 variabel) | Sumber: Kaggle")
