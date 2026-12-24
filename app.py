from flask import Flask, render_template

app = Flask(__name__)

POINT_B = {
    "lat": 42.4907,
    "lng": 78.3936
}

@app.route("/")
def karta():
    return render_template("karta.html", point_b=POINT_B)

if __name__ == "__main__":
    app.run(debug=True)
