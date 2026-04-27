from flask import Flask, render_template, request, redirect, abort

app = Flask(__name__)

# ================= DATA =================
courses = [
    # ================= AI ENGINEER =================
    {
        "id": 1,
        "title": "AI Engineer",
        "image": "https://img.icons8.com/color/96/artificial-intelligence.png",
        "weeks": [
            {
                "week": 1,
                "title": "Introduction to Machine Learning",
                "videos": [
                    {"id": 1, "title": "What is Machine Learning?", "url": "https://www.youtube.com/embed/IpGxLWOIZy4"},
                    {"id": 2, "title": "Supervised vs Unsupervised", "url": "https://www.youtube.com/embed/UzxYlbK2c7E"},
                    {"id": 3, "title": "Model Representation", "url": "https://www.youtube.com/embed/kHwlB_j7Hkc"}
                ]
            },
            {
                "week": 2,
                "title": "Linear Regression",
                "videos": [
                    {"id": 4, "title": "Cost Function", "url": "https://www.youtube.com/embed/h7uPz9zN-wU"},
                    {"id": 5, "title": "Gradient Descent", "url": "https://www.youtube.com/embed/sDv4f4s2SB8"}
                ]
            },
            {
                "week": 3,
                "title": "Logistic Regression",
                "videos": [
                    {"id": 6, "title": "Classification", "url": "https://www.youtube.com/embed/-la3q9d7AKQ"},
                    {"id": 7, "title": "Sigmoid Function", "url": "https://www.youtube.com/embed/LLxFDH2k9tI"}
                ]
            }
        ]
    },

    # ================= DATA ANALYST =================
    {
        "id": 2,
        "title": "Data Analyst",
        "image": "https://img.icons8.com/color/96/combo-chart.png",
        "weeks": [
            {
                "week": 1,
                "title": "Introduction to Data Analysis",
                "videos": [
                    {"id": 101, "title": "What is Data Analysis?", "url": "https://www.youtube.com/embed/r-uOLxNrNk8"},
                    {"id": 102, "title": "Data Analyst Role", "url": "https://www.youtube.com/embed/yZvFH7B6gKI"}
                ]
            },
            {
                "week": 2,
                "title": "Excel Basics",
                "videos": [
                    {"id": 103, "title": "Excel for Beginners", "url": "https://www.youtube.com/embed/Vl0H-qTclOg"},
                    {"id": 104, "title": "Pivot Tables", "url": "https://www.youtube.com/embed/UsdedFoTA68"}
                ]
            },
            {
                "week": 3,
                "title": "SQL Basics",
                "videos": [
                    {"id": 105, "title": "Intro to SQL", "url": "https://www.youtube.com/embed/HXV3zeQKqGY"},
                    {"id": 106, "title": "SELECT Statement", "url": "https://www.youtube.com/embed/27axs9dO7AE"}
                ]
            }
        ]
    },

    # ================= DATA SCIENTIST =================
    {
        "id": 3,
        "title": "Data Scientist",
        "image": "https://img.icons8.com/external-flat-juicy-fish/96/external-data-science-data-science-flat-flat-juicy-fish.png",
        "weeks": [
            {
                "week": 1,
                "title": "Python for Data Science",
                "videos": [
                    {"id": 201, "title": "Python Basics", "url": "https://www.youtube.com/embed/_uQrJ0TkZlc"},
                    {"id": 202, "title": "NumPy Tutorial", "url": "https://www.youtube.com/embed/QUT1VHiLmmI"}
                ]
            },
            {
                "week": 2,
                "title": "Data Visualization",
                "videos": [
                    {"id": 203, "title": "Matplotlib Tutorial", "url": "https://www.youtube.com/embed/UO98lJQ3QGI"},
                    {"id": 204, "title": "Seaborn Tutorial", "url": "https://www.youtube.com/embed/6GUZXDef2U0"}
                ]
            },
            {
                "week": 3,
                "title": "Machine Learning Basics",
                "videos": [
                    {"id": 205, "title": "Intro to ML", "url": "https://www.youtube.com/embed/GwIo3gDZCVQ"},
                    {"id": 206, "title": "Train Test Split", "url": "https://www.youtube.com/embed/0Lt9w-BxKFQ"}
                ]
            }
        ]
    }
]

# ================= PROGRESS =================
progress = {}

# ================= FUNCTIONS =================
def calculate_progress(course):
    total_videos = 0
    completed_videos = 0

    for w in course["weeks"]:
        for v in w["videos"]:
            total_videos += 1
            if progress.get(v["id"]):
                completed_videos += 1

    return int((completed_videos / total_videos) * 100) if total_videos else 0


def calculate_week_progress(week):
    total = len(week["videos"])
    completed = sum(1 for v in week["videos"] if progress.get(v["id"]))
    return int((completed / total) * 100) if total else 0


# ================= ROUTES =================
@app.route("/")
def index():
    course_progress = {c["id"]: calculate_progress(c) for c in courses}
    return render_template("index.html", courses=courses, progress=course_progress)


@app.route("/course/<int:course_id>")
def course(course_id):
    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        return abort(404)

    week_progress = {
        w["week"]: calculate_week_progress(w)
        for w in course["weeks"]
    }

    return render_template(
        "course.html",
        course=course,
        week_progress=week_progress,
        progress=progress
    )


@app.route("/video/<int:video_id>")
def video(video_id):
    found_video = None
    course_id = None

    for c in courses:
        for w in c["weeks"]:
            for v in w["videos"]:
                if v["id"] == video_id:
                    found_video = v
                    course_id = c["id"]  # 🔥 ambil otomatis
                    break

    if not found_video:
        return abort(404)

    return render_template(
        "video.html",
        video=found_video,
        course_id=course_id,
        progress=progress
    )


@app.route("/complete/<int:video_id>")
def complete(video_id):
    progress[video_id] = True
    return redirect(request.referrer or "/")


# ================= RUN =================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
