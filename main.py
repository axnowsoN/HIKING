import streamlit as st
import pandas as pd
from datetime import time
from pathlib import Path

st.set_page_config(page_title="Agenda giornaliera", layout="centered")

st.title("Programma della giornata")

file_attivita = Path("attivita.csv")

if file_attivita.exists():
    df = pd.read_csv(file_attivita)
else:
    df = pd.DataFrame(columns=["orario", "attivita", "priorita", "fatta"])

attivita = st.text_input("Attività")
orario = st.time_input("Orario", value=time(9, 0))
priorita = st.selectbox("Priorità", ["Bassa", "Media", "Alta"])

if st.button("Aggiungi"):
    if attivita.strip() == "":
        st.warning("Scrivi prima un'attività.")
    else:
        nuova_attivita = pd.DataFrame([{
            "orario": orario.strftime("%H:%M"),
            "attivita": attivita,
            "priorita": priorita,
            "fatta": False
        }])

        df = pd.concat([df, nuova_attivita], ignore_index=True)
        df.to_csv(file_attivita, index=False)

        st.success(f"Aggiunto: {attivita} alle {orario.strftime('%H:%M')}")
        st.rerun()

st.divider()

st.subheader("Attività della giornata")

if df.empty:
    st.info("Non hai ancora inserito attività.")
else:
    df = df.sort_values("orario").reset_index(drop=True)

    for i, row in df.iterrows():
        col1, col2, col3 = st.columns([1, 4, 1])

        with col1:
            st.write(row["orario"])

        with col2:
            st.write(f"**{row['attivita']}** — priorità {row['priorita']}")

        with col3:
            fatta = st.checkbox("Fatta", value=bool(row["fatta"]), key=f"fatta_{i}")
            df.loc[i, "fatta"] = fatta

    df.to_csv(file_attivita, index=False)

    st.divider()

    if st.button("Cancella tutte le attività"):
        file_attivita.unlink(missing_ok=True)
        st.rerun()