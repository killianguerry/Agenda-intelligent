import streamlit as st
import json
import os
from datetime import date

DATA_FILE = "data/dates.json"

st.set_page_config(page_title="Agenda Intelligent", page_icon="📚", layout="wide")


def load_dates():
    """Charge les échéances depuis le fichier JSON."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_dates(dates_list):
    """Sauvegarde les échéances dans le fichier JSON."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(dates_list, f, ensure_ascii=False, indent=2, default=str)


# --- Chargement des données en mémoire (session) ---
if "dates" not in st.session_state:
    st.session_state.dates = load_dates()

st.title("📚 Agenda Intelligent — Études d'ingénieur")

# --- Formulaire d'ajout ---
st.subheader("Ajouter une échéance")

with st.form("add_event", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        matiere = st.text_input("Matière / sujet")
        type_event = st.selectbox(
            "Type", ["Partiel", "Examen", "Rendu de projet", "TD/TP", "Autre"]
        )
    with col2:
        event_date = st.date_input("Date", value=date.today())
        note = st.text_area("Notes (optionnel)", height=68)

    submitted = st.form_submit_button("Ajouter")
    if submitted:
        if matiere.strip() == "":
            st.warning("Merci d'indiquer une matière.")
        else:
            st.session_state.dates.append(
                {
                    "matiere": matiere.strip(),
                    "type": type_event,
                    "date": event_date.isoformat(),
                    "note": note.strip(),
                }
            )
            save_dates(st.session_state.dates)
            st.success(f"Échéance ajoutée pour {matiere} le {event_date.strftime('%d/%m/%Y')}.")

st.divider()

# --- Affichage des échéances ---
st.subheader("Échéances à venir")

if not st.session_state.dates:
    st.info("Aucune échéance enregistrée pour le moment.")
else:
    # Trie par date croissante
    sorted_dates = sorted(st.session_state.dates, key=lambda d: d["date"])

    for i, event in enumerate(sorted_dates):
        event_date_obj = date.fromisoformat(event["date"])
        jours_restants = (event_date_obj - date.today()).days

        col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
        with col1:
            st.markdown(f"**{event['matiere']}** — {event['type']}")
            if event["note"]:
                st.caption(event["note"])
        with col2:
            st.write(event_date_obj.strftime("%d/%m/%Y"))
        with col3:
            if jours_restants < 0:
                st.markdown(":gray[Passé]")
            elif jours_restants == 0:
                st.markdown(":red[**Aujourd'hui**]")
            else:
                st.markdown(f":orange[Dans {jours_restants} jours]")
        with col4:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.dates.remove(event)
                save_dates(st.session_state.dates)
                st.rerun()
