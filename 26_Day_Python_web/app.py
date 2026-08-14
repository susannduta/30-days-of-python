import os
import re
from collections import Counter
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
# JINJA2 TEMPLATES

BASE_LAYOUT = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>30 Days of Python - {{ title }}</title>
  <style>
    body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 0; background-color: #f4f6f9; color: #333; }
    header { background-color: #2c3e50; padding: 1rem 2rem; color: white; }
    .menu-container { display: flex; justify-content: space-between; align-items: center; max-width: 1000px; margin: 0 auto; }
    .brand-name { font-size: 1.4rem; font-weight: bold; color: #ecf0f1; text-decoration: none; }
    .nav-lists { list-style: none; display: flex; gap: 1.5rem; margin: 0; padding: 0; }
    .nav-link { color: #ecf0f1; text-decoration: none; font-weight: 500; }
    .nav-link:hover { color: #3498db; }
    .container { max-width: 900px; margin: 2rem auto; padding: 2rem; background: white; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    textarea { width: 100%; height: 200px; padding: 10px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; font-size: 1rem; }
    .btn { background-color: #3498db; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; text-decoration: none; display: inline-block; margin-top: 10px; font-size: 1rem; }
    .btn:hover { background-color: #2980b9; }
    .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem; margin: 1.5rem 0; }
    .stat-card { background: #f8f9fa; padding: 1.5rem; border-left: 4px solid #3498db; border-radius: 4px; text-align: center; }
    .stat-card h3 { margin: 0 0 0.5rem 0; font-size: 1rem; color: #666; }
    .stat-card p { margin: 0; font-size: 1.8rem; font-weight: bold; color: #2c3e50; }
    .tech-lists { list-style: none; padding: 0; }
    .tech { background: #eef2f7; padding: 10px 15px; margin-bottom: 8px; border-radius: 4px; }
  </style>
</head>
<body>
  <header>
    <div class="menu-container">
      <a class="brand-name" href="{{ url_for('home') }}">30DaysOfPython</a>
      <ul class="nav-lists">
        <li><a class="nav-link" href="{{ url_for('home') }}">Home</a></li>
        <li><a class="nav-link" href="{{ url_for('about') }}">About</a></li>
        <li><a class="nav-link" href="{{ url_for('post') }}">Text Analyzer</a></li>
      </ul>
    </div>
  </header>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
"""

HOME_TEMPLATE = BASE_LAYOUT.replace(
    "{% block content %}{% endblock %}",
    """
<div class="container">
  <h1>Welcome to {{ name }}</h1>
  <p>This web application cleans and analyzes text for word count, character count, spaces, and word frequencies.</p>
  <h3>Built with:</h3>
  <ul class="tech-lists">
    {% for tech in techs %}
      <li class="tech">{{ tech }}</li>
    {% endfor %}
  </ul>
</div>
""",
)

ABOUT_TEMPLATE = BASE_LAYOUT.replace(
    "{% block content %}{% endblock %}",
    """
<div class="container">
  <h1>About {{ name }}</h1>
  <p>This application was built as part of the 30 Days of Python challenge to demonstrate Flask web development, routing, and form handling.</p>
</div>
""",
)

POST_TEMPLATE = BASE_LAYOUT.replace(
    "{% block content %}{% endblock %}",
    """
<div class="container">
  <h1>Text Analyzer</h1>
  <form action="{{ url_for('post') }}" method="POST">
    <div>
      <textarea name="content" placeholder="Paste or type your text here..." autofocus required></textarea>
    </div>
    <div>
      <input type="submit" class="btn" value="Process Text" />
    </div>
  </form>
</div>
""",
)

RESULT_TEMPLATE = BASE_LAYOUT.replace(
    "{% block content %}{% endblock %}",
    """
<div class="container">
  <h1>Analysis Results</h1>

  <div class="stats-grid">
    <div class="stat-card">
      <h3>Total Characters</h3>
      <p>{{ num_chars }}</p>
    </div>
    <div class="stat-card">
      <h3>Total Words</h3>
      <p>{{ num_words }}</p>
    </div>
    <div class="stat-card">
      <h3>Spaces Count</h3>
      <p>{{ num_spaces }}</p>
    </div>
  </div>

  <h2>Top Most Frequent Words</h2>
  {% if word_counts %}
    <ul class="tech-lists">
      {% for word, count in word_counts %}
        <li class="tech"><strong>{{ word }}</strong>: {{ count }} time(s)</li>
      {% endfor %}
    </ul>
  {% else %}
    <p>No words found to analyze.</p>
  {% endif %}

  <br />
  <a href="{{ url_for('post') }}" class="btn">Analyze Another Text</a>
</div>
""",
)

# FLASK ROUTES

@app.route("/")
def home():
    techs = ["HTML", "CSS", "Flask", "Python"]
    name = "30 Days Of Python Programming"
    return render_template_string(
        HOME_TEMPLATE, techs=techs, name=name, title="Home"
    )


@app.route("/about")
def about():
    name = "30 Days Of Python Programming"
    return render_template_string(ABOUT_TEMPLATE, name=name, title="About Us")


@app.route("/post", methods=["GET", "POST"])
def post():
    name = "Text Analyzer"
    if request.method == "GET":
        return render_template_string(POST_TEMPLATE, name=name, title=name)

    if request.method == "POST":
        content = request.form.get("content", "")

        # Text calculations
        num_chars = len(content)
        num_spaces = content.count(" ")
        words = re.findall(r"\b\w+\b", content.lower())
        num_words = len(words)
        word_counts = Counter(words).most_common(5)

        return render_template_string(
            RESULT_TEMPLATE,
            num_chars=num_chars,
            num_words=num_words,
            num_spaces=num_spaces,
            word_counts=word_counts,
            title="Analysis Results",
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)