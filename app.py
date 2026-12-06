"""Streamlit UI for Dream11 Genie.

Run:  streamlit run app.py
Needs GROQ_API_KEY in your environment / .env (free Groq key).
"""
import streamlit as st

from agent import answer_question, pick_team
from data import SQUADS

st.set_page_config(page_title="Dream11 Genie", page_icon="🏏", layout="centered")

st.title("🏏 Dream11 Genie")
st.caption("Build a fantasy XI or ask a cricket question about the selected fixture.")

with st.form("genie_request"):
    match = st.selectbox("Pick a fixture", list(SQUADS.keys()))
    request = st.text_area(
        "Ask a cricket question or add XI preferences",
        placeholder="e.g. Who is the best batsman to pick among these squads?",
        height=100,
    )
    generate_column, ask_column = st.columns(2)
    with generate_column:
        generate_xi = st.form_submit_button("Generate my XI", type="primary")
    with ask_column:
        ask_genie = st.form_submit_button("Ask Genie")

if generate_xi:
    with st.spinner("The agent is calling tools and reasoning…"):
        team = pick_team(match, request=request.strip() or None)

    st.subheader(f"Your XI — {team.match}")
    c1, c2 = st.columns(2)
    c1.metric("Captain (2x)", team.captain)
    c2.metric("Vice-captain (1.5x)", team.vice_captain)

    st.table(
        [
            {
                "": "⭐" if p.player == team.captain else ("🔸" if p.player == team.vice_captain else ""),
                "Player": p.player,
                "Role": p.role,
                "Team": p.team,
                "Why": p.reason,
            }
            for p in team.players
        ]
    )
    st.info(f"**Strategy:** {team.strategy}")
elif ask_genie:
    if not request.strip():
        st.warning("Enter a question for Genie first.")
    else:
        with st.spinner("Genie is checking the match data…"):
            answer = answer_question(match, request)
        st.subheader("Genie's answer")
        st.markdown(answer)
