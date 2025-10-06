#routes/subject.py
from flask import Blueprint, render_template
from utils.pandas_utils import read_csv
from config import Config  

subjects_bp = Blueprint("subjects", __name__)

@subjects_bp.route("/subjects")
def subjects():
    df = read_csv()
    df["Absent"] = df["Total"] - df["Present"]
    df["Percent"] = df.apply(
        lambda row: round(row["Present"] / row["Total"] * 100, 2) 
                    if row["Total"] > 0 else 0, 
        axis=1
    )
    df["Status"] = df["Percent"].apply(
        lambda x: "green" if x >= Config.MIN_ATTENDANCE else "red"
    )
    
    return render_template("subjects.html", 
                         subjects=df.to_dict(orient="records"), 
                         min_req=Config.MIN_ATTENDANCE)