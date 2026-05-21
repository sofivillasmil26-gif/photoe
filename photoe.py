import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(page_title="Effetto Fotoelettrico", layout="centered")

# --- DATI E COSTANTI ---
# Lavoro di estrazione in eV per vari metalli
metalli = {
    "Sodio (Na)": 2.3,
    "Alluminio (Al)": 4.1,
    "Rame (Cu)": 4.7,
    "Zinco (Zn)": 4.3,
    "Platino (Pt)": 6.3
}

# Costante di Planck in eV*s
h = 4.136e-15 

# --- TITOLO ---
st.title("L'Equazione dell'Effetto Fotoelettrico")
st.markdown("$$K_{\\text{max}} = hf - W_e$$")
st.write("Sposta lo slider della frequenza e cambia il metallo per vedere come varia l'energia cinetica degli elettroni emessi.")

# --- CONTROLLI INTERATTIVI ---
col1, col2 = st.columns(2)

with col1:
    metallo_scelto = st.selectbox("Scegli il Metallo (Fotocatodo):", list(metalli.keys()))
    We = metalli[metallo_scelto]
    st.info(f"**Lavoro di estrazione ($W_e$):** {We} eV")

with col2:
    f_slider = st.slider("Frequenza della luce ($10^{14}$ Hz)", min_value=0.0, max_value=20.0, value=10.0, step=0.1)
    # Convertiamo il valore dello slider nella frequenza reale
    f_reale = f_slider * 1e14 

# --- CALCOLI FISICI ---
# Calcolo della frequenza di soglia
f0 = We / h
f0_14 = f0 / 1e14 # Convertito per il display

# Calcolo dell'energia cinetica per la frequenza scelta dallo slider
K_max_scelto = (h * f_reale) - We
if K_max_scelto < 0:
    K_max_scelto = 0.0 # Gli elettroni non escono, l'energia cinetica è zero

st.success(f"**Frequenza di soglia ($f_0$):** {f0_14:.2f} $\\times 10^{14}$ Hz  |  **Energia Cinetica ($K_{{\\text{max}}}$):** {K_max_scelto:.2f} eV")

# --- GRAFICO ---
fig, ax = plt.subplots(figsize=(8, 5))

# Generiamo un array di frequenze per tracciare la retta (da 0 a 20 * 10^14 Hz)
f_plot = np.linspace(0, 20, 500)
# Calcoliamo K_max per ogni punto
K_plot = (h * (f_plot * 1e14)) - We
# Sotto la frequenza di soglia, l'energia cinetica è zero
K_plot = np.where(K_plot < 0, 0, K_plot)

# Disegniamo la retta del metallo
ax.plot(f_plot, K_plot, color='#1f77b4', linewidth=2.5, label=f"Retta per {metallo_scelto}")

# Disegniamo il punto interattivo
ax.scatter([f_slider], [K_max_scelto], color='#d62728', s=120, zorder=5, label="Frequenza della luce incidente")

# Linee di riferimento per far capire bene il grafico alla classe
ax.axhline(0, color='black', linewidth=1.2) # Asse X
ax.axvline(f0_14, color='green', linestyle='--', alpha=0.7, label=f"Frequenza di soglia ($f_0$)")

# Stile del grafico
ax.set_xlabel("Frequenza $f$ ($10^{14}$ Hz)", fontsize=12)
ax.set_ylabel("Energia Cinetica Massima $K_{max}$ (eV)", fontsize=12)
ax.set_xlim(0, 20)
ax.set_ylim(-0.2, 5) # Fissiamo la Y così la linea "si sposta" visibilmente al cambio di metallo
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend(loc="upper left")

# Mostriamo il grafico nell'app Streamlit
st.pyplot(fig)
