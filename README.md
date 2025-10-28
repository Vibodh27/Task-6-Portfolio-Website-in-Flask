Here’s a professional and complete **`README.md`** for your **Flask Portfolio Website project**, including **both solutions (code explanations)** and **answers** to each interview question 👇

---

# 🧑‍💻 Flask Portfolio Website

## 🎯 **Objective**

Build a personal portfolio website using **Flask**, **HTML**, and **CSS**, showcasing your profile, skills, and projects with a working contact form.

---

## 🧰 **Tools & Technologies**

* **Python (Flask Framework)**
* **HTML5 / CSS3**
* **Jinja2 Templating**
* **VS Code / Jupyter / Any IDE**

---

## 📁 **Project Folder Structure**

```
portfolio_flask/
│
├── app.py
├── templates/
│   ├── index.html
│   ├── contact.html
│
├── static/
│   ├── style.css
│
└── README.md
```

---

## ⚙️ **Setup & Execution**

1. **Install Flask**

   ```bash
   pip install flask
   ```

2. **Run Application**

   ```bash
   python app.py
   ```

3. **Access Web App**

   ```
   http://127.0.0.1:5000/
   ```

---

## 🌐 **App Features**

* Home page showing **name**, **skills**, and **projects**
* **Contact form** to send a message (prints data to console)
* **Dynamic rendering** using Flask + Jinja2
* Clean and responsive **UI** with CSS

---

## 🧩 **Core Code Summary**

### **1️⃣ Flask Routing**

Defined routes in `app.py`:

```python
@app.route('/')
def index():
    return render_template("index.html", name="Vibodh", role="Python Developer")
```

➡ **Purpose:** Handles navigation — tells Flask what to display at each URL.

---

### **2️⃣ Passing Data to Template**

```python
return render_template("index.html", name="Vibodh", skills=["Python", "Flask"])
```

➡ **Explanation:** Variables (`name`, `skills`) are passed to `index.html` for dynamic display.

---

### **3️⃣ Handling Forms**

```python
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        message = request.form['message']
        print(username, email, message)
```

➡ **Purpose:** Captures form input when user clicks **Submit** (POST method).

---

### **4️⃣ Using Jinja2 in HTML**

Inside `index.html`:

```html
<h1>{{ name }}</h1>
<ul>
  {% for skill in skills %}
    <li>{{ skill }}</li>
  {% endfor %}
</ul>
```

➡ **Explanation:** `{{ }}` displays variables; `{% %}` runs loops or conditions.

---

### **5️⃣ Linking CSS (Static Files)**

```html
<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
```

➡ **Explanation:** `url_for()` tells Flask to find static assets properly.

---

## 🧠 **Interview Questions and Solutions**

| No.    | Question                            | **Answer + Example / Code**                                                                                                                                                                  |
| ------ | ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1**  | What is a template in Flask?        | A template is an HTML file used to generate dynamic pages. Flask uses Jinja2 to replace placeholders with real data. <br>🔹 *Example:* `return render_template('index.html', name="Vibodh")` |
| **2**  | What’s Jinja2?                      | Jinja2 is Flask’s built-in templating engine that lets you embed Python variables and logic in HTML. <br>🔹 *Example:* `{{ name }}` or `{% for skill in skills %}`                           |
| **3**  | How do you pass data to a template? | By sending variables to `render_template()`. <br>🔹 *Example:* `render_template("index.html", name="Vibodh", skills=["Python", "Flask"])`                                                    |
| **4**  | How are forms handled in Flask?     | Using `request.form` to get form data from POST requests. <br>🔹 *Example:* `username = request.form['username']`                                                                            |
| **5**  | What is render_template()?          | A Flask function that renders HTML files stored in the `templates` folder. <br>🔹 *Example:* `return render_template("contact.html")`                                                        |
| **6**  | How to style your app?              | Add CSS in `/static` and link it with `url_for('static', filename='style.css')`. <br>🔹 *Example:* `<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">`            |
| **7**  | What’s POST vs GET method in forms? | `GET` → retrieves data (visible in URL). <br>`POST` → sends data securely (hidden from URL). <br>🔹 *Example:* `@app.route('/contact', methods=['POST'])`                                    |
| **8**  | What are static files?              | Non-changing files like CSS, JS, images served from the `/static` directory.                                                                                                                 |
| **9**  | How is routing done in Flask?       | Using `@app.route()` decorator. <br>🔹 *Example:* `@app.route('/about')` defines `/about` page route.                                                                                        |
| **10** | Can Flask serve HTML/CSS/JS?        | Yes, Flask serves HTML via templates and CSS/JS via static files. <br>🔹 *Example:* Templates → `/templates`, CSS → `/static`                                                                |

---

## 📦 **Deliverables**

* `app.py` → Flask backend
* `templates/` → HTML templates (index & contact)
* `static/` → CSS files
* `README.md` → Documentation with interview prep answers

---

## 🧾 **Expected Outcome**

✅ Working Flask app that displays:

* Your **name, skills, and projects** dynamically
* A **contact form** for user input
* Professionally styled webpage using CSS

---
