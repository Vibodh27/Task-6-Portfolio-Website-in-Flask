from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    name = "Vibodh Deshpande"
    role = "Software Developer | Python & Flask Enthusiast"
    skills = ["Python", "Flask", "HTML", "CSS", "SQL"]
    projects = [
        {"title": "Flask REST API", "desc": "API for managing user data"},
        {"title": "Data Analysis with Pandas", "desc": "Analyzed sales data using Python"},
        {"title": "Automated Lawn Cleaner", "desc": "Arduino-based robot project"},
    ]
    return render_template("index.html", name=name, role=role, skills=skills, projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        message = request.form['message']
        print(f"Message from {username} ({email}): {message}")
        return render_template("contact.html", success=True)
    return render_template("contact.html", success=False)

if __name__ == '__main__':
    app.run(debug=True)
