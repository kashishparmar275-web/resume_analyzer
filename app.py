from flask import Flask, render_template,request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    found_skills = []
    missing_skills = []
    percentage = 0

    if request.method == "POST":
        role = request.form["role"]
        resume = request.form["resume"]

        resume = resume.lower()

        if role == "1":
             skills = ["python","machine learning","sql","data analysis"]
        elif role == "2":
             skills = ["accounting","tally","gst","excel"]

        found_skills = []
        missing_skills = []
        for skill in skills:
             if skill in resume:
                  found_skills.append(skill)
             else:
                  missing_skills.append(skill)

        total = len(skills)
        found = len(found_skills)

        percentage = (found / total) * 100

        print(role)
        print(resume)

    return render_template("index.html",
                           found_skills=found_skills,
                           missing_skills=missing_skills,
                           percentage=percentage)

if __name__ == "__main__":
        app.run(debug=True)