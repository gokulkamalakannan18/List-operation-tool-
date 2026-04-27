from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Store list items
my_list = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add():
    item = request.form.get("item")

    if item:
        my_list.append(item)
        return jsonify({"status": "success"})

    return jsonify({"status": "fail"})

@app.route("/remove", methods=["POST"])
def remove():
    item = request.form.get("item")

    if item in my_list:
        my_list.remove(item)
        return jsonify({"status": "removed"})

    return jsonify({"status": "not found"})

@app.route("/sort", methods=["POST"])
def sort():
    my_list.sort()
    return jsonify({"status": "sorted"})

@app.route("/clear", methods=["POST"])
def clear():
    my_list.clear()
    return jsonify({"status": "cleared"})

@app.route("/get")
def get_items():
    return jsonify(my_list)

if __name__ == "__main__":
    app.run(debug=True)