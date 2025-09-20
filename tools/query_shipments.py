import pandas as pd

def query_shipments_by_origin(port_name: str, path="data/shipments.csv"):
    df = pd.read_csv(path)
    impacted = df[df["origin_port"].str.lower() == str(port_name).lower()]
    return impacted.to_dict(orient="records")
