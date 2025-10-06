#utils/pandas_utils.py
import pandas as pd
import datetime

def read_csv():
    import pandas as pd
    try:
        df = pd.read_csv("attendance.csv")
    except FileNotFoundError:
        df = pd.DataFrame(columns=["Subject", "Days", "Total", "Present", "Absent"])
        df.to_csv("attendance.csv", index=False)
        
    for col in ["Total", "Present", "Absent"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

    return df

def write_csv(df):
    df.to_csv("attendance.csv",index=False)

def get_today_subjects(df):
    today= datetime.datetime.today().strftime("%A")

    df["Days"] = df["Days"].astype(str)
    return df[df["Days"].str.contains(today,na=False)]
