import json
from dotenv import load_dotenv
from openai import OpenAI
from rag.retriever import get_retriever

load_dotenv()
client = OpenAI()
retriever = get_retriever(k=2)

def classify_event(event: dict) -> dict:
    user = f"Event Title: {event['title']}\nEvent Summary: {event['summary']}"
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Classify supply chain events into JSON"},
            {"role": "user", "content": user}
        ],
        temperature=0
    )
    txt = resp.choices[0].message.content.strip()
    try:
        data = json.loads(txt)
    except Exception:
        data = {"type": "Port Delay", "severity": 4, "geo_city": "Chennai", "confidence": 0.6}
    return data

def retrieve_evidence(query_text: str):
    return retriever.get_relevant_documents(query_text)

def explain_alert(event: dict, impacts: list, docs: list) -> str:
    context = "\n---\n".join([d.page_content[:800] for d in docs]) if docs else "No retrieved sources."
    impacts_str = "\n".join([f"- {s['po_id']}: risk {s['risk_score']} (ETA in {s['days_to_eta']}d)" for s in impacts]) or "No impacted shipments."
    prompt = f"Event: {event['title']} - {event['summary']}\n\nImpacted shipments:\n{impacts_str}\n\nEvidence:\n{context}\n\nWrite a 120-180 word alert with recommendations."
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a supply chain risk advisor."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )
    return resp.choices[0].message.content
