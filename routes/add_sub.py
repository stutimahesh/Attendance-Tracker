#routes/add_sub.py
from flask import Blueprint, render_template, request, redirect, url_for
from utils.pandas_utils import read_csv, write_csv
import pandas as pd

add_sub_bp = Blueprint("add_sub", __name__)

@add_sub_bp.route("/add_sub", methods=["GET", "POST"])
def add_subject():
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        days = request.form.get("days", "")
        
        # Get Total and Present from the form
        total = int(request.form.get("total", 0))
        present = int(request.form.get("present", 0))
        
        # Validation
        if not subject:
            return "Subject name is required!", 400
        if not days:
            return "Please select at least one day!", 400
        
        # Calculate absent
        absent = total - present

        df = read_csv()
        
        # Check for duplicates
        if subject in df["Subject"].values:
            return "Subject already exists!", 400

        # Add new subject with the form values
        new_row = pd.DataFrame([{
            "Subject": subject,
            "Days": days,
            "Total": total,
            "Present": present,
            "Absent": absent
        }])
        df = pd.concat([df, new_row], ignore_index=True)

        write_csv(df)
        return redirect(url_for("subjects.subjects"))

    return render_template("add_sub.html")