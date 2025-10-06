#roues/config.py
from flask import Blueprint, request, redirect, url_for
from config import Config  

config_bp = Blueprint("config", __name__)

@config_bp.route("/set_min", methods=["POST"])
def set_min():
    try:
        min_att = int(request.form.get("min_att"))
        if 0 <= min_att <= 100:
            Config.MIN_ATTENDANCE = min_att
        else:
            return "Attendance must be between 0 and 100!", 400
    except (ValueError, TypeError):
        return "Invalid attendance percentage!", 400
    
    return redirect(url_for("subjects.subjects"))