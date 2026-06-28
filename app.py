"""
Proyecto de Estadística I
================================================
Análisis Estadístico — Encuesta Estudiantil UAP 2026
Universidad Amazónica de Pando

Estructura (Sidebar):
  0. Portada / Header
  1. Variables del Estudio
  2. Población y Muestra
  3. Tablas de Frecuencia
  4. Análisis por Carrera
  5. Medidas Descriptivas

CSV fuente: encuesta.csv
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.colors as pc
from scipy import stats

# ─────────────────────────────────────────────────────────────
# #AZUL: CONFIGURACIÓN DE PÁGINA
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Análisis Estadístico — Encuesta UAP 2026",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# #VERDE: ESTILOS
# ─────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] { font-family: 'Sora', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #0a0f1e 0%, #0d1b2a 50%, #0a1628 100%);
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #080e1a 0%, #0a1422 100%);
    border-right: 1px solid #1e3a5f;
}
[data-testid="stSidebar"] .stRadio label {
    color: #8899aa !important;
    font-size: 0.85rem;
    padding: 4px 0;
}
[data-testid="stSidebar"] .stRadio [aria-checked="true"] + div {
    color: #00d4ff !important;
}

/* ── Títulos ── */
.main-header {
    background: linear-gradient(90deg, #00d4ff 0%, #0099cc 50%, #0066ff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 2.4rem;
    font-weight: 700;
    letter-spacing: -1px;
    margin-bottom: 0;
    line-height: 1.2;
}
.sub-header {
    color: #8899aa;
    font-size: 0.9rem;
    font-weight: 300;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}
.section-title {
    color: #cce4ff;
    font-size: 1.3rem;
    font-weight: 700;
    letter-spacing: -0.3px;
    margin-bottom: 0.2rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #1e3a5f;
}
.section-subtitle {
    color: #556677;
    font-size: 0.8rem;
    margin-bottom: 1.2rem;
}

/* ── Info box ── */
.info-box {
    background: linear-gradient(135deg, #0d2035 0%, #0a1a2e 100%);
    border-left: 4px solid #00d4ff;
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.4rem;
    margin-bottom: 1.4rem;
    color: #aabbcc;
    font-size: 0.92rem;
    line-height: 1.75;
}
.info-box strong { color: #00d4ff; }

/* ── Métricas ── */
.metric-card {
    background: linear-gradient(145deg, #0d1f35, #112244);
    border: 1px solid #1e3a5f;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.8rem;
    box-shadow: 0 4px 20px rgba(0,212,255,.05);
}
.metric-label {
    color: #6688aa;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 0.35rem;
}
.metric-value {
    color: #00d4ff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.4rem;
    font-weight: 600;
    line-height: 1.2;
}
.metric-sub { color: #445566; font-size: 0.72rem; margin-top: 0.25rem; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: #080e1a;
    border-radius: 10px;
    gap: 3px;
    padding: 3px;
}
.stTabs [data-baseweb="tab"] {
    color: #556677;
    border-radius: 7px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: .4px;
}
.stTabs [aria-selected="true"] {
    background: #1e3a5f !important;
    color: #00d4ff !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #1e3a5f;
}

/* ── Tabla HTML estilo UAP ── */
.uap-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.82rem;
    margin-bottom: 1rem;
}
.uap-table th {
    background: #0d2040;
    color: #00d4ff;
    padding: 8px 10px;
    text-align: center;
    font-weight: 600;
    letter-spacing: 0.5px;
    border: 1px solid #1e3a5f;
}
.uap-table td {
    padding: 6px 10px;
    text-align: center;
    border: 1px solid #1a2e4a;
    color: #aabbcc;
}
.uap-table tr:nth-child(even) td { background: #0a1828; }
.uap-table tr:last-child td {
    background: #0d2040;
    color: #00d4ff;
    font-weight: 600;
}

hr { border-color: #1e3a5f; margin: 1.8rem 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# #ROJO: BASE LAYOUT PLOTLY
# ─────────────────────────────────────────────────────────────

BASE_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Sora, sans-serif", color="#8899aa", size=12),
    title_font=dict(color="#cce4ff", size=14),
    xaxis=dict(gridcolor="#1e3a5f", zerolinecolor="#1e3a5f"),
    yaxis=dict(gridcolor="#1e3a5f", zerolinecolor="#1e3a5f"),
    margin=dict(l=20, r=20, t=50, b=30),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8899aa")),
)

# Paleta UAP principal (azul-cian)
UAP_COLORS = [
    "#00d4ff", "#0099cc", "#0066ff", "#00aaee", "#33bbff",
    "#0055cc", "#44ccff", "#0077bb", "#55ddff", "#003388",
]

# ─────────────────────────────────────────────────────────────
# #VERDE: CARGA DEL CSV Y CÁLCULO
# ─────────────────────────────────────────────────────────────

@st.cache_data
def cargar_datos(path: str = "encuesta.csv") -> pd.DataFrame:
    df = pd.read_csv(path, encoding="utf-8-sig")

    required = {
        "Nombre Completo", "RU", "Carrera",
        "¿Has utilizado plataformas virtuales?",
        "Frecuencia de acceso", "Plataformas utilizadas",
        "Actividades más frecuentes", "¿Experimentas problemas?",
        "¿Qué priorizarías?", "Nivel de satisfacción",
    }
    if not required.issubset(df.columns):
        st.error(f"El CSV no contiene las columnas requeridas.")
        st.stop()

    # Estandarizar valores
    df["¿Has utilizado plataformas virtuales?"] = (
        df["¿Has utilizado plataformas virtuales?"]
        .str.strip()
        .replace({"SI": "Sí", "Aveces": "A veces", "NO": "No", "No": "No"})
    )
    df["Frecuencia de acceso"] = (
        df["Frecuencia de acceso"].str.strip()
        .replace({"Aveces": "A veces", "Raramente": "Raramente",
                  "Diaria": "Diaria", "Nunca": "Nunca"})
    )
    df["¿Experimentas problemas?"] = (
        df["¿Experimentas problemas?"].str.strip()
        .replace({"Aveces": "A veces", "Raramente": "Raramente",
                  "Frecuentemente": "Frecuentemente",
                  "Siempre": "Siempre", "Nunca": "Nunca"})
    )
    df["Nivel de satisfacción"] = pd.to_numeric(df["Nivel de satisfacción"], errors="coerce")

    # Facultad derivada
    facultad_map = {
        "Arquitectura": "ACyT",
        "Ingeniería Biomédica": "ACyT",
        "Ingeniería Civil": "ACyT",
        "Ingeniería de Sistemas": "ACyT",
        "Ingeniería Financiera": "ACyT",
        "Ingeniería Industrial": "ACyT",
    }
    df["Facultad"] = df["Carrera"].map(facultad_map)

    return df.reset_index(drop=True)


df = cargar_datos()
n = len(df)

# ─────────────────────────────────────────────────────────────
# #VERDE: HELPERS
# ─────────────────────────────────────────────────────────────

def fmt(n_val, dec=0):
    return f"{n_val:,.{dec}f}"


def tabla_freq(serie: pd.Series, orden: list) -> pd.DataFrame:
    """
    Construye tabla de frecuencias completa:
    Categoría, fi, fr, fr%, Fi (acum.), Fr (acum.), Fr% (acum.)
    """
    vc = serie.value_counts()
    fi = pd.Series([vc.get(k, 0) for k in orden], index=orden)
    total = fi.sum()

    tf = pd.DataFrame({
        "Categoría / Valor": orden,
        "fi": fi.values,
        "fr": (fi.values / total).round(4),
        "fr%": ((fi.values / total) * 100).round(2),
    })
    tf["Fi (acum.)"] = tf["fi"].cumsum()
    tf["Fr (acum.)"] = tf["fr"].cumsum().round(4)
    tf["Fr% (acum.)"] = tf["fr%"].cumsum().round(2)

    total_row = pd.DataFrame([{
        "Categoría / Valor": "TOTAL",
        "fi": total,
        "fr": round(tf["fr"].sum(), 4),
        "fr%": round(tf["fr%"].sum(), 2),
        "Fi (acum.)": tf["Fi (acum.)"].iloc[-1],
        "Fr (acum.)": round(tf["Fr (acum.)"].iloc[-1], 4),
        "Fr% (acum.)": round(tf["Fr% (acum.)"].iloc[-1], 2),
    }])
    return pd.concat([tf, total_row], ignore_index=True)


def mostrar_tabla(tf: pd.DataFrame):
    st.dataframe(
        tf,
        use_container_width=True,
        hide_index=True,
        column_config={
            "fi":           st.column_config.NumberColumn("fi",           format="%d"),
            "fr":           st.column_config.NumberColumn("fr",           format="%.4f"),
            "fr%":          st.column_config.NumberColumn("fr%",          format="%.2f%%"),
            "Fi (acum.)":   st.column_config.NumberColumn("Fi (acum.)",   format="%d"),
            "Fr (acum.)":   st.column_config.NumberColumn("Fr (acum.)",   format="%.4f"),
            "Fr% (acum.)":  st.column_config.NumberColumn("Fr% (acum.)",  format="%.2f%%"),
        }
    )


# ─────────────────────────────────────────────────────────────
# #AZUL: SIDEBAR — NAVEGACIÓN
# ─────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 0.5rem;">
        <div style="font-size:2.2rem;">🎓</div>
        <div style="color:#00d4ff; font-weight:700; font-size:0.95rem; letter-spacing:1px;">UAP 2026</div>
        <div style="color:#445566; font-size:0.72rem; margin-top:2px;">Encuesta Estudiantil</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    seccion = st.radio(
        "Navegar a:",
        options=[
            "🏠  Portada",
            "📋  Variables del Estudio",
            "👥  Población y Muestra",
            "📊  Tablas de Frecuencia",
            "🎓  Análisis por Carrera",
            "📐  Medidas Descriptivas",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown(f"""
    <div style="color:#2a4060; font-size:0.72rem; text-align:center; line-height:1.8;">
        n = <span style="color:#00d4ff;">311</span> estudiantes<br>
        Variables: <span style="color:#00d4ff;">11</span><br>
        Carreras: <span style="color:#00d4ff;">6</span>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 0 — PORTADA
# ─────────────────────────────────────────────────────────────

if seccion == "🏠  Portada":

    st.markdown('<p class="main-header">ANÁLISIS ESTADÍSTICO</p>', unsafe_allow_html=True)
    st.markdown('<p class="main-header" style="font-size:1.6rem;">Encuesta Estudiantil UAP 2026</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Universidad Amazónica de Pando · Estadística I</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <strong>Objetivo del estudio:</strong> Describir el uso, satisfacción y percepción de mejora
        de las plataformas virtuales por parte de los estudiantes activos de la UAP.<br><br>
        <strong>Herramienta:</strong> Encuesta estructurada — Google Forms<br>
        <strong>Periodo:</strong> Año académico 2026 &nbsp;|&nbsp;
        <strong>Escala de satisfacción:</strong> Likert 1–5 (1 = Muy insatisfecho … 5 = Muy satisfecho)
    </div>
    """, unsafe_allow_html=True)

    # Métricas generales
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""<div class="metric-card">
            <div class="metric-label">🎓 Total encuestados</div>
            <div class="metric-value">311</div>
            <div class="metric-sub">estudiantes activos UAP</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="metric-card">
            <div class="metric-label">📚 Carreras</div>
            <div class="metric-value">6</div>
            <div class="metric-sub">Arq · BioMéd · Civil · Sist · Fin · Ind</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="metric-card">
            <div class="metric-label">🔬 Variables analizadas</div>
            <div class="metric-value">11</div>
            <div class="metric-sub">cualitativas y cuantitativas</div>
        </div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""<div class="metric-card">
            <div class="metric-label">🏛️ Unidad académica</div>
            <div class="metric-value">1</div>
            <div class="metric-sub">ACyT</div>
        </div>""", unsafe_allow_html=True)

    st.divider()

    # Tabla de metadatos institucionales
    st.markdown('<p class="section-title">Ficha del Estudio</p>', unsafe_allow_html=True)

    meta = {
        "Universidad": "Universidad Amazónica de Pando (UAP)",
        "Carrera(s)": "Arquitectura · Ing. Biomédica · Ing. Civil · Ing. Sistemas · Ing. Financiera · Ing. Industrial",
        "Unidad Académica": "ACyT",
        "Objetivo": "Describir el uso, satisfacción y percepción de mejora de las plataformas virtuales",
        "Herramienta": "Encuesta estructurada — Google Forms",
        "Población estudiada": "Estudiantes activos UAP — Año académico 2026",
        "Total encuestados (n)": "311",
        "Total variables": "11 (cualitativas y cuantitativas)",
        "Tipo de muestreo": "Estratificado proporcional por carrera",
        "Periodo de aplicación": "Año académico 2026",
        "Escala de satisfacción": "Likert 1–5 (1 = Muy insatisfecho … 5 = Muy satisfecho)",
    }
    df_meta = pd.DataFrame(list(meta.items()), columns=["Campo", "Descripción"])
    st.dataframe(df_meta, use_container_width=True, hide_index=True,
                 column_config={
                     "Campo": st.column_config.TextColumn(width="medium"),
                     "Descripción": st.column_config.TextColumn(width="large"),
                 })


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 1 — VARIABLES DEL ESTUDIO
# ─────────────────────────────────────────────────────────────

elif seccion == "📋  Variables del Estudio":

    st.markdown('<p class="main-header">Variables del Estudio</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Clasificación y rol de cada variable en el análisis</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        El estudio contempla <strong>11 variables</strong> en total. Las variables
        <em>RU del estudiante</em> y <em>Nombre completo</em> actúan como identificadores
        y no se analizan estadísticamente. La variable cuantitativa principal es el
        <strong>Nivel de satisfacción (Likert 1–5)</strong>.
    </div>
    """, unsafe_allow_html=True)

    vars_data = [
        ("Carrera", "Cualitativa nominal", "Nominal", "Variable de estratificación"),
        ("Facultad / Unidad Académica", "Cualitativa nominal", "Nominal", "Agrupación institucional"),
        ("Uso de plataformas", "Cualitativa ordinal", "Ordinal", "Indicador de adopción"),
        ("Frecuencia de acceso", "Cualitativa ordinal", "Ordinal", "Intensidad de uso"),
        ("Plataformas utilizadas", "Cualitativa nominal multivaluada", "Nominal", "Herramientas específicas"),
        ("Actividad más frecuente", "Cualitativa nominal", "Nominal", "Comportamiento en plataforma"),
        ("Frecuencia de interrupciones", "Cualitativa ordinal", "Ordinal", "Barrera de conectividad"),
        ("Mejora prioritaria", "Cualitativa nominal multivaluada", "Nominal", "Necesidades percibidas"),
        ("Nivel de satisfacción (1–5) ★", "Cuantitativa discreta", "Ordinal-intervalar", "Variable cuantitativa principal"),
        ("RU del estudiante", "Cuantitativa discreta", "Razón", "Identificador — no analizada"),
        ("Nombre completo", "Cualitativa nominal", "Nominal", "Identificador — no analizada"),
    ]
    df_vars = pd.DataFrame(vars_data, columns=["Variable", "Tipo", "Escala de medición", "Rol en el análisis"])
    st.dataframe(df_vars, use_container_width=True, hide_index=True,
                 column_config={
                     "Variable": st.column_config.TextColumn(width="medium"),
                     "Tipo": st.column_config.TextColumn(width="medium"),
                     "Escala de medición": st.column_config.TextColumn(width="medium"),
                     "Rol en el análisis": st.column_config.TextColumn(width="large"),
                 })

    st.divider()

    # Gráfico de distribución de tipos de variable
    st.markdown('<p class="section-title">📊 Distribución por tipo de variable</p>', unsafe_allow_html=True)

    tipos = {
        "Cualitativa nominal": 5,
        "Cualitativa ordinal": 3,
        "Cuantitativa discreta": 2,
        "Multivaluada": 2,
    }
    fig = go.Figure(go.Pie(
        labels=list(tipos.keys()),
        values=list(tipos.values()),
        marker=dict(colors=UAP_COLORS[:4]),
        hole=0.4,
        textposition="inside",
        textinfo="percent+label",
        textfont=dict(size=11),
    ))
    fig.update_layout(**BASE_LAYOUT, height=380, title="Tipos de variables en el estudio (n=11)")
    st.plotly_chart(fig, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 2 — POBLACIÓN Y MUESTRA
# ─────────────────────────────────────────────────────────────

elif seccion == "👥  Población y Muestra":

    st.markdown('<p class="main-header">Población y Muestra</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Muestreo estratificado proporcional por carrera</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <strong>Tipo de muestreo:</strong> Estratificado proporcional por carrera dentro de la Unidad Académica ACyT.<br>
        <strong>Definición de estrato:</strong> Cada carrera constituye un estrato independiente.<br>
        <strong>Criterio:</strong> La muestra de cada carrera refleja su peso en la matrícula total.<br>
        <strong>Ventaja:</strong> Garantiza representatividad de todas las carreras, incluso las más pequeñas.<br>
        <strong>Alternativa descartada:</strong> Muestreo aleatorio simple — riesgo de sub-representar
        carreras minoritarias (Ing. Industrial con solo n=27).
    </div>
    """, unsafe_allow_html=True)

    # Tabla resumen distribución
    st.markdown('<p class="section-title">Distribución de la Muestra por Carrera (Estrato)</p>', unsafe_allow_html=True)

    carreras = df["Carrera"].value_counts()
    satis_por_carrera = df.groupby("Carrera")["Nivel de satisfacción"]
    medias = satis_por_carrera.mean().round(4)
    desv = satis_por_carrera.std().round(4)
    facultad_tab = {
        "Arquitectura": "ACyT",
        "Ingeniería Biomédica": "ACyT",
        "Ingeniería Civil": "ACyT",
        "Ingeniería de Sistemas": "ACyT",
        "Ingeniería Financiera": "ACyT",
        "Ingeniería Industrial": "ACyT",
    }
    orden_carreras = [
        "Arquitectura", "Ingeniería Biomédica", "Ingeniería Civil",
        "Ingeniería de Sistemas", "Ingeniería Financiera", "Ingeniería Industrial"
    ]

    dist_data = []
    for c in orden_carreras:
        ni = carreras.get(c, 0)
        dist_data.append({
            "Carrera (Estrato)": c,
            "Facultad": facultad_tab.get(c, "—"),
            "Muestra (n)": ni,
            "Prop. en muestra": round(ni / n, 4),
            "% Muestra": f"{ni/n*100:.2f}%",
            "Satisfacción media": round(medias.get(c, 0), 4),
            "Desv. Estándar": round(desv.get(c, 0), 4),
        })
    dist_data.append({
        "Carrera (Estrato)": "TOTAL",
        "Facultad": "UAP",
        "Muestra (n)": n,
        "Prop. en muestra": 1.0000,
        "% Muestra": "100.00%",
        "Satisfacción media": np.nan,
        "Desv. Estándar": np.nan,
    })
    df_dist = pd.DataFrame(dist_data)

    col_tab, col_chart = st.columns([1, 1])

    with col_tab:
        st.dataframe(df_dist, use_container_width=True, hide_index=True,
                     column_config={
                         "Muestra (n)": st.column_config.NumberColumn(format="%d"),
                         "Prop. en muestra": st.column_config.NumberColumn(format="%.4f"),
                     })

    with col_chart:
        df_dist_plot = df_dist[df_dist["Carrera (Estrato)"] != "TOTAL"].copy()
        df_dist_plot["n"] = df_dist_plot["Muestra (n)"].astype(int)

        fig = go.Figure(go.Bar(
            x=df_dist_plot["Carrera (Estrato)"],
            y=df_dist_plot["n"],
            marker=dict(color=UAP_COLORS[:6], line=dict(color="#00d4ff", width=0.5)),
            text=df_dist_plot["n"],
            textposition="outside",
            textfont=dict(color="#8899aa", size=11),
        ))
        fig.update_layout(**BASE_LAYOUT,
                          title="Distribución de la muestra por carrera",
                          xaxis_tickangle=-20, height=360,
                          xaxis_title="Carrera",
                          yaxis_title="n (estudiantes)")
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Justificación del muestreo
    st.markdown('<p class="section-title">Justificación del Tipo de Muestreo</p>', unsafe_allow_html=True)

    justif = [
        ("Tipo de muestreo", "Estratificado proporcional por carrera dentro de la Unidad Académica ACyT"),
        ("Definición de estrato", "Cada carrera constituye un estrato independiente"),
        ("Criterio de proporcionalidad", "La muestra de cada carrera refleja su peso en la matrícula total"),
        ("Ventaja principal", "Garantiza representatividad de todas las carreras, incluso las más pequeñas"),
        ("Alternativa descartada", "Muestreo aleatorio simple — riesgo de sub-representar carreras minoritarias (Ing. Industrial)"),
        ("Cobertura", "311 estudiantes de 6 carreras — 1 unidad académica (ACyT)"),
    ]
    st.dataframe(pd.DataFrame(justif, columns=["Elemento", "Descripción"]),
                 use_container_width=True, hide_index=True)


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 3 — TABLAS DE FRECUENCIA
# ─────────────────────────────────────────────────────────────

elif seccion == "📊  Tablas de Frecuencia":

    st.markdown('<p class="main-header">Tablas de Frecuencia — Variables Clave</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Frecuencias absolutas, relativas y acumuladas</p>', unsafe_allow_html=True)

    # ── TABLA 1: Uso de plataformas ──────────────────────────

    st.markdown('<p class="section-title">Tabla 1 — Uso de plataformas virtuales</p>', unsafe_allow_html=True)

    orden_uso = ["Sí", "A veces", "No"]
    tf_uso = tabla_freq(df["¿Has utilizado plataformas virtuales?"], orden_uso)

    col_t, col_g = st.columns([1, 1])
    with col_t:
        mostrar_tabla(tf_uso)
    with col_g:
        data_uso = tf_uso[tf_uso["Categoría / Valor"] != "TOTAL"]
        fig = go.Figure(go.Pie(
            labels=data_uso["Categoría / Valor"],
            values=data_uso["fi"],
            marker=dict(colors=["#00d4ff", "#0099cc", "#1e3a5f"]),
            hole=0.4,
            textposition="inside",
            textinfo="percent+label",
            textfont=dict(size=12),
        ))
        fig.update_layout(**BASE_LAYOUT, height=330,
                          title="Uso de plataformas virtuales (%)")
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── TABLA 2: Frecuencia de acceso ────────────────────────

    st.markdown('<p class="section-title">Tabla 2 — Frecuencia de acceso a plataformas</p>', unsafe_allow_html=True)

    orden_freq = ["Diaria", "A veces", "Raramente", "Nunca"]
    tf_freq = tabla_freq(df["Frecuencia de acceso"], orden_freq)

    col_t2, col_g2 = st.columns([1, 1])
    with col_t2:
        mostrar_tabla(tf_freq)
    with col_g2:
        data_freq = tf_freq[tf_freq["Categoría / Valor"] != "TOTAL"]
        fig2 = go.Figure(go.Bar(
            x=data_freq["Categoría / Valor"],
            y=data_freq["fi"],
            marker=dict(color=UAP_COLORS[:4], line=dict(color="#00d4ff", width=0.5)),
            text=data_freq["fi"],
            textposition="outside",
            textfont=dict(color="#8899aa", size=11),
        ))
        fig2.update_layout(**BASE_LAYOUT, title="Frecuencia de acceso a plataformas",
                           height=330, xaxis_title="Frecuencia", yaxis_title="fi")
        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ── TABLA 3: Interrupciones ──────────────────────────────

    st.markdown('<p class="section-title">Tabla 3 — Frecuencia de interrupciones durante clases en línea</p>', unsafe_allow_html=True)

    orden_int = ["Nunca", "Raramente", "A veces", "Frecuentemente", "Siempre"]
    tf_int = tabla_freq(df["¿Experimentas problemas?"], orden_int)

    col_t3, col_g3 = st.columns([1, 1])
    with col_t3:
        mostrar_tabla(tf_int)
    with col_g3:
        data_int = tf_int[tf_int["Categoría / Valor"] != "TOTAL"]
        colors_int = ["#003388", "#1e3a5f", "#0099cc", "#00ccaa", "#ff8844"]
        fig3 = go.Figure(go.Bar(
            x=data_int["Categoría / Valor"],
            y=data_int["fi"],
            marker=dict(color=colors_int, line=dict(color="#00d4ff", width=0.4)),
            text=data_int["fi"],
            textposition="outside",
            textfont=dict(color="#8899aa", size=11),
        ))
        fig3.update_layout(**BASE_LAYOUT, title="Frecuencia de interrupciones en clases en línea",
                           height=330, xaxis_title="Categoría", yaxis_title="fi")
        st.plotly_chart(fig3, use_container_width=True)

    st.divider()

    # ── TABLA 4: Satisfacción general ───────────────────────

    st.markdown('<p class="section-title">Tabla 4 — Nivel de satisfacción con plataformas virtuales (1–5)</p>', unsafe_allow_html=True)

    orden_sat = [
        "1 — Muy insatisfecho", "2 — Insatisfecho",
        "3 — Neutro", "4 — Satisfecho", "5 — Muy satisfecho"
    ]
    sat_labels = {
        1: "1 — Muy insatisfecho", 2: "2 — Insatisfecho",
        3: "3 — Neutro", 4: "4 — Satisfecho", 5: "5 — Muy satisfecho"
    }
    df["Satisfacción (etiq)"] = df["Nivel de satisfacción"].map(sat_labels)
    tf_sat = tabla_freq(df["Satisfacción (etiq)"], orden_sat)

    col_t4, col_g4 = st.columns([1, 1])
    with col_t4:
        mostrar_tabla(tf_sat)
    with col_g4:
        data_sat = tf_sat[tf_sat["Categoría / Valor"] != "TOTAL"]
        colors_sat = ["#cc2244", "#ff6633", "#ffaa00", "#00aadd", "#00d4ff"]
        fig4 = go.Figure(go.Bar(
            x=data_sat["Categoría / Valor"],
            y=data_sat["fi"],
            marker=dict(color=colors_sat, line=dict(color="#00d4ff", width=0.4)),
            text=data_sat["fi"],
            textposition="outside",
            textfont=dict(color="#8899aa", size=11),
        ))
        fig4.update_layout(**BASE_LAYOUT, title="Distribución de satisfacción estudiantil",
                           xaxis_tickangle=-15, height=360,
                           xaxis_title="Nivel de satisfacción", yaxis_title="fi")
        st.plotly_chart(fig4, use_container_width=True)

    st.divider()

    # ── TABLA 5: Distribución por carrera ───────────────────

    st.markdown('<p class="section-title">Tabla 5 — Distribución de muestra por carrera</p>', unsafe_allow_html=True)

    orden_carrera = [
        "Arquitectura", "Ingeniería Biomédica", "Ingeniería Civil",
        "Ingeniería de Sistemas", "Ingeniería Financiera", "Ingeniería Industrial"
    ]
    tf_carrera = tabla_freq(df["Carrera"], orden_carrera)

    col_t5, col_g5 = st.columns([1, 1])
    with col_t5:
        mostrar_tabla(tf_carrera)
    with col_g5:
        data_c = tf_carrera[tf_carrera["Categoría / Valor"] != "TOTAL"]
        fig5 = go.Figure(go.Bar(
            x=data_c["Categoría / Valor"],
            y=data_c["fi"],
            marker=dict(color=UAP_COLORS[:6], line=dict(color="#00d4ff", width=0.5)),
            text=data_c["fi"],
            textposition="outside",
            textfont=dict(color="#8899aa", size=11),
        ))
        fig5.update_layout(**BASE_LAYOUT, title="Distribución de la muestra por carrera",
                           xaxis_tickangle=-20, height=360,
                           xaxis_title="Carrera", yaxis_title="fi")
        st.plotly_chart(fig5, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 4 — ANÁLISIS POR CARRERA
# ─────────────────────────────────────────────────────────────

elif seccion == "🎓  Análisis por Carrera":

    st.markdown('<p class="main-header">Análisis de Satisfacción por Carrera</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Tablas de frecuencia individuales y comparativa</p>', unsafe_allow_html=True)

    orden_sat = [
        "1 — Muy insatisfecho", "2 — Insatisfecho",
        "3 — Neutro", "4 — Satisfecho", "5 — Muy satisfecho"
    ]
    sat_labels = {
        1: "1 — Muy insatisfecho", 2: "2 — Insatisfecho",
        3: "3 — Neutro", 4: "4 — Satisfecho", 5: "5 — Muy satisfecho"
    }
    df["Satisfacción (etiq)"] = df["Nivel de satisfacción"].map(sat_labels)

    orden_carreras = [
        "Arquitectura", "Ingeniería Biomédica", "Ingeniería Civil",
        "Ingeniería de Sistemas", "Ingeniería Financiera", "Ingeniería Industrial"
    ]
    colors_sat_carrera = ["#cc2244", "#ff6633", "#ffaa00", "#00aadd", "#00d4ff"]

    # Tabla por carrera individual
    for carrera in orden_carreras:
        df_c = df[df["Carrera"] == carrera]
        nc = len(df_c)
        st.markdown(f'<p class="section-title">Satisfacción — {carrera} &nbsp; (n = {nc})</p>', unsafe_allow_html=True)

        tf_c = tabla_freq(df_c["Satisfacción (etiq)"], orden_sat)

        col_tab, col_graf = st.columns([1, 1])
        with col_tab:
            mostrar_tabla(tf_c)
        with col_graf:
            data_c = tf_c[tf_c["Categoría / Valor"] != "TOTAL"]
            fig = go.Figure(go.Bar(
                x=data_c["Categoría / Valor"],
                y=data_c["fi"],
                marker=dict(color=colors_sat_carrera, line=dict(color="#00d4ff", width=0.4)),
                text=data_c["fi"],
                textposition="outside",
                textfont=dict(color="#8899aa", size=10),
            ))
            fig.update_layout(**BASE_LAYOUT, title=f"Satisfacción — {carrera}",
                              xaxis_tickangle=-15, height=300,
                              xaxis_title="Nivel", yaxis_title="fi")
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

    # Tabla resumen comparativa
    st.markdown('<p class="section-title">📋 Tabla Resumen Comparativa — Satisfacción por Carrera</p>', unsafe_allow_html=True)

    resumen_rows = []
    for c in orden_carreras:
        sub = df[df["Carrera"] == c]["Nivel de satisfacción"].dropna()
        moda_val = sub.mode().iloc[0] if not sub.mode().empty else "—"
        resumen_rows.append({
            "Carrera": c,
            "n": len(sub),
            "Media": round(sub.mean(), 4),
            "Mediana": sub.median(),
            "Moda": int(moda_val),
            "Desv. Std.": round(sub.std(), 4),
            "Min": int(sub.min()),
            "Max": int(sub.max()),
            "CV (%)": f"{sub.std()/sub.mean()*100:.2f}%",
        })
    # Global
    g = df["Nivel de satisfacción"].dropna()
    resumen_rows.append({
        "Carrera": "GLOBAL (311 estudiantes)",
        "n": len(g),
        "Media": round(g.mean(), 4),
        "Mediana": g.median(),
        "Moda": int(g.mode().iloc[0]),
        "Desv. Std.": round(g.std(), 4),
        "Min": int(g.min()),
        "Max": int(g.max()),
        "CV (%)": f"{g.std()/g.mean()*100:.2f}%",
    })
    df_resumen = pd.DataFrame(resumen_rows)

    col_tr, col_gr = st.columns([1, 1])
    with col_tr:
        st.dataframe(df_resumen, use_container_width=True, hide_index=True,
                     column_config={
                         "n": st.column_config.NumberColumn(format="%d"),
                         "Media": st.column_config.NumberColumn(format="%.4f"),
                         "Desv. Std.": st.column_config.NumberColumn(format="%.4f"),
                     })

    with col_gr:
        # Satisfacción media por carrera en barras
        df_res_plot = df_resumen[df_resumen["Carrera"] != "GLOBAL (311 estudiantes)"].copy()
        media_global = df_resumen[df_resumen["Carrera"] == "GLOBAL (311 estudiantes)"]["Media"].values[0]

        fig_res = go.Figure()
        fig_res.add_trace(go.Bar(
            x=df_res_plot["Carrera"],
            y=df_res_plot["Media"],
            marker=dict(color=UAP_COLORS[:6], line=dict(color="#00d4ff", width=0.5)),
            text=df_res_plot["Media"].apply(lambda x: f"{x:.4f}"),
            textposition="outside",
            textfont=dict(color="#8899aa", size=10),
            name="Media por carrera",
        ))
        # Línea media global
        fig_res.add_hline(
            y=media_global, line_dash="dash",
            line_color="#ff8844", line_width=1.5,
            annotation_text=f"Media global: {media_global:.4f}",
            annotation_font_color="#ff8844",
        )
        fig_res.update_layout(**BASE_LAYOUT,
                              title="Satisfacción media por carrera",
                              xaxis_tickangle=-20, height=360,
                              xaxis_title="Carrera",
                              yaxis_title="Media (1–5)",
                              yaxis_range=[0, 4.2])
        st.plotly_chart(fig_res, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# #ROJO: SECCIÓN 5 — MEDIDAS DESCRIPTIVAS
# ─────────────────────────────────────────────────────────────

elif seccion == "📐  Medidas Descriptivas":

    st.markdown('<p class="main-header">Medidas Descriptivas</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Satisfacción estudiantil — Escala Likert 1–5 · n = 311</p>', unsafe_allow_html=True)

    sat = df["Nivel de satisfacción"].dropna()

    # ── 5.1 Métricas principales ─────────────────────────────
    st.markdown('<p class="section-title">5.1 Medidas de Tendencia Central</p>', unsafe_allow_html=True)

    media = round(sat.mean(), 4)
    mediana = sat.median()
    moda = int(sat.mode().iloc[0])

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📊 Media aritmética (x̄)</div>
            <div class="metric-value">{media}</div>
            <div class="metric-sub">Σ(xi·fi) / n = 923/311 — satisfacción neutra-leve</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📍 Mediana (Me)</div>
            <div class="metric-value">{mediana:.1f}</div>
            <div class="metric-sub">Posición (n+1)/2 = 156° — 50% calificó ≤ 3</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">🏆 Moda (Mo)</div>
            <div class="metric-value">{moda}</div>
            <div class="metric-sub">Valor con mayor fi = 78 — Respuesta: Satisfecho</div>
        </div>""", unsafe_allow_html=True)

    # Tabla formal tendencia central
    tc_data = [
        ("Media aritmética", "x̄", f"{media}", "Σ(xi·fi) / n = 923/311", "Satisfacción promedio: neutra-leve"),
        ("Mediana", "Me", "3.0000", "Valor en posición (n+1)/2 = 156°", "50% calificó ≤ 3, 50% ≥ 3"),
        ("Moda", "Mo", "4.0000", "Valor con mayor fi = 78", "Respuesta más frecuente: Satisfecho"),
    ]
    st.dataframe(pd.DataFrame(tc_data, columns=["Medida", "Símbolo", "Valor", "Fórmula", "Interpretación"]),
                 use_container_width=True, hide_index=True)

    st.divider()

    # ── 5.2 Medidas de dispersión ───────────────────────────
    st.markdown('<p class="section-title">5.2 Medidas de Dispersión</p>', unsafe_allow_html=True)

    rango = sat.max() - sat.min()
    varianza = round(sat.var(), 4)
    desv_std = round(sat.std(), 4)
    cv = round((sat.std() / sat.mean()) * 100, 4)
    q1 = sat.quantile(0.25)
    q3 = sat.quantile(0.75)
    riq = q3 - q1
    li_tukey = q1 - 1.5 * riq
    ls_tukey = q3 + 1.5 * riq

    d1, d2, d3, d4 = st.columns(4)
    with d1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📏 Rango (R)</div>
            <div class="metric-value">{int(rango)}</div>
            <div class="metric-sub">Xmáx − Xmín = 5 − 1</div>
        </div>""", unsafe_allow_html=True)
    with d2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📐 Desv. estándar (s)</div>
            <div class="metric-value">{desv_std}</div>
            <div class="metric-sub">Cada est. se aleja ±1.33 de x̄</div>
        </div>""", unsafe_allow_html=True)
    with d3:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📊 Varianza (s²)</div>
            <div class="metric-value">{varianza}</div>
            <div class="metric-sub">Σfi(xi−x̄)² / (n−1)</div>
        </div>""", unsafe_allow_html=True)
    with d4:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📉 Coef. variación (CV)</div>
            <div class="metric-value">{cv:.2f}%</div>
            <div class="metric-sub">Datos HETEROGÉNEOS (CV &gt; 30%)</div>
        </div>""", unsafe_allow_html=True)

    disp_data = [
        ("Rango", "R", f"{int(rango):.4f}", "Xmáx − Xmín = 5 − 1", "Toda la escala fue utilizada"),
        ("Varianza muestral", "s²", f"{varianza}", "Σfi(xi−x̄)² / (n−1) = 546.07/310", "Promedio de desviaciones cuadráticas"),
        ("Desviación estándar", "s", f"{desv_std}", "√s² = √1.7603", "Cada estudiante se aleja ±1.33 de la media"),
        ("Coef. de variación", "CV", f"{cv:.4f}", "(s/x̄)×100 = 1.3267/2.9678", "44.7% → datos HETEROGÉNEOS (CV > 30%)"),
        ("Cuartil 1", "Q1", f"{q1:.4f}", "Percentil 25 de la distribución", "25% de estudiantes: satisfacción ≤ 2"),
        ("Cuartil 3", "Q3", f"{q3:.4f}", "Percentil 75 de la distribución", "75% de estudiantes: satisfacción ≤ 4"),
        ("Rango intercuartílico", "RIQ", f"{riq:.4f}", "Q3 − Q1 = 4 − 2", "Rango del 50% central de los datos"),
        ("Límite inf. Tukey", "Li", f"{li_tukey:.4f}", "Q1 − 1.5×RIQ = 2 − 3", "Sin valores atípicos (todos ≥ 1)"),
        ("Límite sup. Tukey", "Ls", f"{ls_tukey:.4f}", "Q3 + 1.5×RIQ = 4 + 3", "Sin valores atípicos (todos ≤ 5)"),
    ]
    st.dataframe(pd.DataFrame(disp_data, columns=["Medida", "Símbolo", "Valor", "Fórmula", "Interpretación"]),
                 use_container_width=True, hide_index=True)

    st.divider()

    # ── 5.3 Forma de la distribución ────────────────────────
    st.markdown('<p class="section-title">5.3 Forma de la Distribución</p>', unsafe_allow_html=True)

    g1_val = round(stats.skew(sat), 4)
    g2_val = round(stats.kurtosis(sat), 4)  # exceso (Fisher)

    f1, f2 = st.columns(2)
    with f1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📈 Asimetría Fisher (g₁)</div>
            <div class="metric-value">{g1_val}</div>
            <div class="metric-sub">Leve sesgo negativo — distribución casi simétrica</div>
        </div>""", unsafe_allow_html=True)
    with f2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📉 Curtosis exceso (g₂)</div>
            <div class="metric-value">{g2_val}</div>
            <div class="metric-sub">Platicúrtica (g₂ &lt; 0) — distribución achatada</div>
        </div>""", unsafe_allow_html=True)

    forma_data = [
        ("Asimetría (Fisher)", "g₁", f"{g1_val}", "Leve sesgo negativo (g₁ ≈ 0)", "Distribución casi simétrica. Cola leve hacia valores bajos"),
        ("Curtosis (exceso)", "g₂", f"{g2_val}", "Platicúrtica (g₂ < 0)", "Distribución achatada: datos dispersos uniformemente en 1–5"),
        ("Relación Mo−Me−x̄", "—", "Mo > Me > x̄", "4 > 3 > 2.97", "Confirma asimetría negativa leve; no sesgo pronunciado"),
        ("Valores atípicos", "—", "0", "Sin outliers (método Tukey)", "Variabilidad intrínseca, no causada por errores de captura"),
    ]
    st.dataframe(pd.DataFrame(forma_data, columns=["Medida", "Símbolo", "Valor", "Tipo de distribución", "Interpretación"]),
                 use_container_width=True, hide_index=True)

    st.divider()

    # ── 5.4 Tabla completa + gráficas ───────────────────────
    st.markdown('<p class="section-title">5.4 Tabla Completa de Frecuencias — Satisfacción (para Histograma)</p>', unsafe_allow_html=True)

    sat_labels = {
        1: "1 — Muy insatisfecho", 2: "2 — Insatisfecho",
        3: "3 — Neutro", 4: "4 — Satisfecho", 5: "5 — Muy satisfecho"
    }
    df["Satisfacción (etiq)"] = df["Nivel de satisfacción"].map(sat_labels)
    orden_sat = list(sat_labels.values())

    # Construir con xi·fi
    fi_vals = df["Nivel de satisfacción"].value_counts().sort_index()
    total_fi = fi_vals.sum()
    xi_fi = [(i, fi_vals.get(i, 0), fi_vals.get(i, 0) * i) for i in range(1, 6)]

    tf_full_rows = []
    fi_cum, fr_cum = 0, 0.0
    for xi, fi, xifi in xi_fi:
        fr = round(fi / total_fi, 4)
        fi_cum += fi
        fr_cum = round(fr_cum + fr, 4)
        tf_full_rows.append({
            "xi": xi, "Etiqueta": sat_labels[xi],
            "fi": fi, "fr": fr, "fr%": f"{fr*100:.2f}%",
            "Fi acum.": fi_cum, "Fr acum.": fr_cum,
            "Fr% acum.": f"{fr_cum*100:.2f}%",
            "xi·fi": xifi,
        })
    tf_full_rows.append({
        "xi": np.nan, "Etiqueta": "TOTAL",
        "fi": total_fi, "fr": 1.0, "fr%": "100.00%",
        "Fi acum.": total_fi, "Fr acum.": 1.0,
        "Fr% acum.": "100.00%",
        "xi·fi": sum(r["xi·fi"] for r in tf_full_rows if isinstance(r["xi"], int)),
    })
    df_full = pd.DataFrame(tf_full_rows)

    col_tf, col_gf = st.columns([1.2, 1])
    with col_tf:
        st.dataframe(df_full, use_container_width=True, hide_index=True,
                     column_config={
                         "fi": st.column_config.NumberColumn(format="%d"),
                         "fr": st.column_config.NumberColumn(format="%.4f"),
                         "Fi acum.": st.column_config.NumberColumn(format="%d"),
                         "Fr acum.": st.column_config.NumberColumn(format="%.4f"),
                         "xi·fi": st.column_config.NumberColumn(format="%d"),
                     })
        st.markdown("""
        <div class="info-box" style="font-size:0.8rem; margin-top:0.5rem;">
            <strong>★ Fórmulas:</strong><br>
            x̄ = Σ(xi·fi)/n = 923/311 = 2.9678<br>
            s² = Σ(xi−x̄)²·fi/(n−1) = 546.07/310 = 1.7603<br>
            s = √1.7603 = 1.3267 &nbsp;|&nbsp; CV = (s/x̄)×100 = 44.7%
        </div>
        """, unsafe_allow_html=True)

    with col_gf:
        # Histograma satisfacción
        data_hist = df_full[df_full["Etiqueta"] != "TOTAL"]
        colors_sat5 = ["#cc2244", "#ff6633", "#ffaa00", "#00aadd", "#00d4ff"]

        tab_h1, tab_h2 = st.tabs(["📊 Histograma (barras)", "🥧 Distribución (torta)"])

        with tab_h1:
            fig_h = go.Figure(go.Bar(
                x=data_hist["Etiqueta"],
                y=data_hist["fi"],
                marker=dict(color=colors_sat5, line=dict(color="#00d4ff", width=0.4)),
                text=data_hist["fi"],
                textposition="outside",
                textfont=dict(color="#8899aa", size=11),
            ))
            fig_h.update_layout(**BASE_LAYOUT,
                                title="Histograma — Satisfacción estudiantil (fi)",
                                xaxis_tickangle=-15, height=340,
                                xaxis_title="Nivel de satisfacción",
                                yaxis_title="fi")
            st.plotly_chart(fig_h, use_container_width=True)

        with tab_h2:
            fig_p = go.Figure(go.Pie(
                labels=data_hist["Etiqueta"],
                values=data_hist["fi"],
                marker=dict(colors=colors_sat5),
                hole=0.4,
                textposition="inside",
                textinfo="percent+label",
                textfont=dict(size=10),
            ))
            fig_p.update_layout(**BASE_LAYOUT, height=340,
                                title="Distribución porcentual de satisfacción")
            st.plotly_chart(fig_p, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# #AZUL: FOOTER
# ─────────────────────────────────────────────────────────────

st.markdown("""
<div style="text-align:center; color:#2a4060; font-size:0.75rem; padding:1.5rem 0 2rem;">
    Análisis Estadístico — Encuesta Estudiantil UAP 2026 · Estadística I ·
    Streamlit · Plotly · Pandas
</div>
""", unsafe_allow_html=True)
