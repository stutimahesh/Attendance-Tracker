#routes/mark.py
from flask import Blueprint, render_template, request , redirect, url_for
from utils.pandas_utils import read_csv,write_csv, get_today_subjects

mark_bp = Blueprint("mark", __name__)

@mark_bp.route("/mark_attendance", methods=["GET", "POST"])
def mark_attendance():
    df = read_csv()
    subjects_today = get_today_subjects(df)

    if request.method == "POST":
        for _, row in subjects_today.iterrows():
            subject = row["Subject"]
            action = request.form.get(subject)

            if action == "Present":
                mask = df["Subject"] == subject
                df.loc[mask, "Present"] += 1
                df.loc[mask, "Total"] += 1
            elif action =="Absent":
                mask = df["Subject"] == subject
                df.loc[mask, "Total"] += 1

        write_csv(df)
        return redirect(url_for("index"))
    return render_template("mark_attendance.html",subjects= subjects_today.to_dict(orient= "records"))