import streamlit as st
import pandas as pd

st.title("📊 Análisis de Datos")

st.write("En esta sección puedes explorar y visualizar datos del daño y spa.")

# Dataset de ejemplo
ventas = {
    "Trait": ["All Star", "Genisis", "Corrupted", "Bloodlust"],
    "Daño": [50000, 45000, 40000, 30000],
    "SPA": [60000, 50000, 45000, 35000]
}

import pandas as pd
df = pd.DataFrame(ventas)

st.subheader("📑 Datos de Presupuesto Municipal")
st.dataframe(df)

# Cálculo de balance
df["Balance"] = df["Daño"] - df["SPA"]

st.subheader("📈 Gráfico de Daño vs Gasto")
st.bar_chart(df.set_index("Trait")[ ["Daño", "SPA"] ])

st.success("Análisis básico generado correctamente.")