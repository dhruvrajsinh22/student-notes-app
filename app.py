import os, requests
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
URL = os.environ["SUPABASE_URL"] + "/rest/v1/notes"
KEY = os.environ["SUPABASE_KEY"]
HEADERS = {"apikey": KEY, "Authorization": f"Bearer {KEY}",
           "Content-Type": "application/json"}

PAGE = """
<h1>Student Notes (Cloud App)</h1>
<form method="post">
  <input name="content" placeholder="Write a note" required>
  <button>Save</button>
</form>
<ul>{% for n in notes %}<li>{{ n.content }}</li>{% endfor %}</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        requests.post(URL, headers=HEADERS, json={"content": request.form["content"]})
        return redirect("/")
    notes = requests.get(URL + "?order=id.desc", headers=HEADERS).json()
    return render_template_string(PAGE, notes=notes)

if __name__ == "__main__":
    app.run(debug=True)
