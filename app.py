from flask import Flask, render_template, request, redirect, session, url_for, flash
import pyrebase
import json
import os
from functools import wraps

# Import agent functions
from agents.data_extraction import extract_data_function
from agents.mapping_analysis import mapping_analysis_agent
from agents.curation_scoring import curation_scoring_agent
from agents.scheduling import scheduling_agent
from agents.wise_agent import wise_agent_generate_questions, wise_agent_update_memo

# Create Flask app
app = Flask(__name__)
app.secret_key = "venturelens_secret"

# Firebase config
with open("firebase_config.json") as f:
    firebase_config = json.load(f)

firebase = pyrebase.initialize_app(firebase_config)
auth = firebase.auth()
db = firebase.database()

# Ensure folders exist
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# ---------------- Helper ----------------
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            flash("Please login first.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

def get_user_output_path(user):
    path = os.path.join("outputs", user)
    os.makedirs(path, exist_ok=True)
    return path

# ---------------- Routes ----------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if "user" in session:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        try:
            auth.create_user_with_email_and_password(email, password)
            flash("Account created! Please login.", "success")
            return redirect(url_for("login"))
        except Exception as e:
            flash("Error: " + str(e), "danger")
    return render_template("signup.html", no_navbar=True)

@app.route("/login", methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        try:
            auth.sign_in_with_email_and_password(email, password)
            session["user"] = email
            return redirect(url_for("dashboard"))
        except Exception as e:
            flash("Invalid credentials, try again!", "danger")
    return render_template("login.html", no_navbar=True)

@app.route("/logout")
@login_required
def logout():
    session.pop("user", None)
    flash("Logged out successfully!", "info")
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=session["user"], no_navbar=True)

# ---------------- Data Extraction ----------------
@app.route("/extract_data", methods=["POST"])
@login_required
def extract_data():
    request.form = request.form.copy()
    request.form["user"] = session["user"]
    extracted_data = extract_data_function(request).json["data"]

    # Save extracted data locally
    user_path = get_user_output_path(session["user"])
    with open(os.path.join(user_path, "extracted_data.json"), "w") as f:
        json.dump(extracted_data, f, indent=4)

    flash("Data extracted successfully!", "success")
    return redirect(url_for("mapping_analysis"))

# ---------------- Mapping & Analysis ----------------
@app.route("/mapping-analysis")
@login_required
def mapping_analysis():
    user_path = get_user_output_path(session["user"])
    extracted_file = os.path.join(user_path, "extracted_data.json")
    if not os.path.exists(extracted_file):
        flash("No extracted data found. Please upload files first.", "warning")
        return redirect(url_for("dashboard"))

    with open(extracted_file, "r") as f:
        extracted_data = json.load(f)

    memo = mapping_analysis_agent(extracted_data)
    # Save memo locally
    with open(os.path.join(user_path, "memo.json"), "w") as f:
        json.dump(memo, f, indent=4)

    scorecard = curation_scoring_agent(memo)
    # Save scorecard locally
    with open(os.path.join(user_path, "scorecard.json"), "w") as f:
        json.dump(scorecard, f, indent=4)

    schedule = scheduling_agent(memo, session["user"])
    # Save scheduled call locally
    with open(os.path.join(user_path, "scheduled_call.json"), "w") as f:
        json.dump(schedule, f, indent=4)

    return render_template("mapping_analysis.html", memo=memo, scorecard=scorecard, schedule=schedule, no_navbar=True)

# ---------------- Curation & Scoring ----------------
@app.route("/curation-scoring")
@login_required
def curation_scoring():
    user_path = get_user_output_path(session["user"])
    memo_file = os.path.join(user_path, "memo.json")
    if not os.path.exists(memo_file):
        flash("No memo found. Please run Mapping & Analysis first.", "warning")
        return redirect(url_for("dashboard"))

    with open(memo_file, "r") as f:
        memo = json.load(f)

    scorecard = curation_scoring_agent(memo)
    return render_template("curation_scoring.html", scorecard=scorecard, no_navbar=True)

# ---------------- Scheduled Call ----------------
@app.route("/scheduled-call")
@login_required
def scheduled_call():
    user_path = get_user_output_path(session["user"])
    schedule_file = os.path.join(user_path, "scheduled_call.json")
    if not os.path.exists(schedule_file):
        flash("No scheduled call found. Please run Mapping & Analysis first.", "warning")
        return redirect(url_for("dashboard"))

    with open(schedule_file, "r") as f:
        schedule = json.load(f)

    return render_template("scheduled_call.html", schedule=schedule, no_navbar=True)

# ---------------- Wise Agent ----------------
@app.route("/wise-agent", methods=["GET", "POST"])
@login_required
def wise_agent():
    user_path = get_user_output_path(session["user"])
    memo_file = os.path.join(user_path, "memo.json")

    if not os.path.exists(memo_file):
        flash("No memo found. Please run Mapping & Analysis first.", "warning")
        return redirect(url_for("dashboard"))

    with open(memo_file, "r") as f:
        memo = json.load(f)

    if request.method == "POST":
        # Collect responses
        responses = {key: value for key, value in request.form.items()}
        updated_memo = wise_agent_update_memo(memo, responses)

        # Save updated memo
        with open(os.path.join(user_path, "final_memo.json"), "w") as f:
            json.dump(updated_memo, f, indent=4)

        flash("Founder responses saved! Memo updated.", "success")
        return redirect(url_for("mapping_analysis"))

    # GET: generate questions
    questions = wise_agent_generate_questions(memo)
    return render_template("wise_agent.html", questions=questions, no_navbar=True)
# ---------------- Run App ----------------
if __name__ == "__main__":
    app.run(debug=True)
