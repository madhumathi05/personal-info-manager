from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        city = request.form["city"]
        hobbies = request.form["hobbies"]
        return render_template("profile.html", name=name, age=age, city=city, hobbies=hobbies.split(","))
    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)
