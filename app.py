import streamlit as st
from dotenv import load_dotenv
from tools.fetch_event import fetch_event
from tools.query_shipments import query_shipments_by_origin
from tools.score_risk import score_risk
from orchestrator import classify_event, retrieve_evidence, explain_alert

load_dotenv()
st.set_page_config(page_title="Supply Chain Risk Prototype", page_icon="🚢", layout="wide")
st.title("🚢 Supply Chain Risk Manager — Prototype v0")

event = fetch_event()
st.subheader("1) Incoming Event")
st.json(event)

st.subheader("2) AI Classification")
cls = classify_event(event)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Type", cls.get("type", "—"))
c2.metric("Severity", cls.get("severity", "—"))
c3.metric("City", cls.get("geo_city", "—"))
c4.metric("Confidence", f'{cls.get("confidence",0):.2f}')

st.subheader("3) Retrieved Evidence (RAG)")
query = f"{cls.get('geo_city','')} port strike delay"
docs = retrieve_evidence(query) if cls.get("geo_city") else []
if not docs:
    st.info("No evidence retrieved.")
else:
    for i, d in enumerate(docs, 1):
        with st.expander(f"Source {i}"):
            st.write(d.page_content)

st.subheader("4) Impacted Shipments")
shipments = query_shipments_by_origin(cls.get("geo_city", ""))
st.dataframe(shipments, use_container_width=True)

st.subheader("5) Risk Scores")
scored = score_risk({"severity": cls.get("severity", 3)}, shipments)
st.dataframe(scored, use_container_width=True)

st.subheader("6) AI Alert")
alert = explain_alert(event, scored, docs)
st.write(alert)
