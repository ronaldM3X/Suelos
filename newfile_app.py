import streamlit as st
import pandas as pd

st.set_page_config(page_title="Geotecnia Pro", layout="centered")

st.title("🌱 Geotecnia Interactiva: Fase de Suelos")
st.markdown("Selecciona los datos que te da el problema y observa el diagrama en vivo.")

# --- BARRA LATERAL ---
st.sidebar.header("📥 Datos de Entrada")

# Elegir qué datos ingresar
tipo_entrada = st.sidebar.multiselect(
    "¿Qué datos conoces?",
    ["Peso Húmedo (Wm)", "Peso Seco (Ws)", "Volumen Total (Vt)", "Gravedad Específica (Gs)"],
    default=["Peso Húmedo (Wm)", "Peso Seco (Ws)", "Volumen Total (Vt)", "Gravedad Especifica (Gs)"]
)

inputs = {}
if "Peso Húmedo (Wm)" in tipo_entrada: inputs['wm'] = st.sidebar.number_input("Wm (g)", value=1150.0)
if "Peso Seco (Ws)" in tipo_entrada: inputs['ws'] = st.sidebar.number_input("Ws (g)", value=950.0)
if "Volumen Total (Vt)" in tipo_entrada: inputs['vt'] = st.sidebar.number_input("Vt (cm³)", value=600.0)
if "Gravedad Específica (Gs)" in tipo_entrada: inputs['gs'] = st.sidebar.number_input("Gs", value=2.65)

# --- CÁLCULOS ---
if len(inputs) >= 4:
    wm, ws, vt, gs = inputs['wm'], inputs['ws'], inputs['vt'], inputs['gs']
    
    # Lógica de fases
    ww = wm - ws
    vs = ws / gs
    vw = ww / 1.0  # Densidad agua = 1
    vv = vt - vs
    va = vv - vw
    
    # Relaciones
    e = vv / vs
    w = (ww / ws) * 100
    s = (vw / vv) * 100

    # --- DIAGRAMA DE FASES VISUAL ---
    st.subheader("🖼️ Diagrama de Fases Actualizado")
    
    # Crear una barra de progreso apilada o visualización sencilla
    st.write(f"**Volumen Total: {vt} cm³**")
    st.error(f"Aire: {va:.2f} cm³")
    st.info(f"Agua: {vw:.2f} cm³ (Peso: {ww:.2f} g)")
    st.success(f"Sólidos: {vs:.2f} cm³ (Peso: {ws:.2f} g)")

    # --- MÉTRICAS PRINCIPALES ---
    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Relación de Vacíos (e)", f"{e:.3f}")
    m2.metric("Humedad (w)", f"{w:.1f}%")
    m3.metric("Saturación (S)", f"{s:.1f}%")
    
else:
    st.info("💡 Por favor, ingresa los 4 datos básicos en la barra lateral para ver los resultados.")
