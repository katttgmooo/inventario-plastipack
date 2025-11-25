import streamlit as st
import numpy as np
import pandas as pd

# ===== ESTILOS CSS PARA QUE SE VEA MODERNO =====
st.markdown("""
    <style>
    .big-button {
        background-color: #2E86C1;
        color: white;
        padding: 12px 25px;
        border-radius: 10px;
        font-size: 18px;
        border: none;
        cursor: pointer;
    }
    .title-app {
        text-align: center;
        font-size: 32px;
        color: #1A5276;
        font-weight: bold;
    }
    .card {
        padding: 15px;
        background-color: #EBF5FB;
        border-radius: 12px;
        margin-bottom: 15px;
        border-left: 6px solid #1A5276;
    }
    </style>
""", unsafe_allow_html=True)

# ===== TÍTULO =====
st.markdown('<p class="title-app">📦 Modelo Matricial de Inventarios – PlastiPack</p>', unsafe_allow_html=True)

st.write("Simulador visual basado en matrices, vectores y transformaciones lineales.")


# ===== PANEL LATERAL =====
with st.sidebar:
    st.header("⚙ Ingrese los datos")

    st.subheader("Inventario Inicial")
    inv1 = st.number_input("Botellas 500 ml", min_value=0.0, step=1.0)
    inv2 = st.number_input("Tapas rosca", min_value=0.0, step=1.0)
    inv3 = st.number_input("Envases 1 litro", min_value=0.0, step=1.0)

    st.subheader("Demanda diaria")
    dem1 = st.number_input("Demanda botellas", min_value=0.0, step=1.0)
    dem2 = st.number_input("Demanda tapas", min_value=0.0, step=1.0)
    dem3 = st.number_input("Demanda envases", min_value=0.0, step=1.0)

    st.subheader("Reposición cada 3 días")
    rep1 = st.number_input("Reposición botellas", min_value=0.0, step=1.0)
    rep2 = st.number_input("Reposición tapas", min_value=0.0, step=1.0)
    rep3 = st.number_input("Reposición envases", min_value=0.0, step=1.0)

    dias = st.slider("📆 Días a simular", 1, 30, 5)

    simular_btn = st.button("🚀 Simular Inventario", help="Haz clic para ejecutar el modelo")


# ===== SIMULACIÓN =====
if simular_btn:
    I0 = np.array([inv1, inv2, inv3])
    D = np.array([dem1, dem2, dem3])
    R = np.array([rep1, rep2, rep3])

    A = np.identity(3)
    inventario = I0.copy()

    resultados = []
    quiebre = False

    for t in range(1, dias + 1):
        b = -D
        if t % 3 == 0:
            b += R

        inventario = A @ inventario + b
        resultados.append(inventario.copy())

        if np.any(inventario < 0):
            quiebre = True

    df = pd.DataFrame(
        resultados,
        columns=["Botellas", "Tapas", "Envases"]
    )
    df.index = np.arange(1, dias + 1)

    # ===== BLOQUE DE RESULTADOS =====
    st.markdown('<div class="card"><h3>📊 Resultados de la Simulación</h3></div>', unsafe_allow_html=True)
    st.table(df)

    st.line_chart(df)

    if quiebre:
        st.error("⚠ Se detectó quiebre de stock en algún producto.")
    else:
        st.success("✔ No hubo quiebre de stock. El sistema de reposición funciona bien.")
