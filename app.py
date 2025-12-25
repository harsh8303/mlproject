from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)


with open("regmodel.pkl", "rb") as f:
    pickle_model = pickle.load(f)

model = pickle_model["model"]
preprocessor = pickle_model["preprocessor"]
label_encoder = pickle_model["label_encoder"]


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        data = {
            "sleep_hours": [float(request.form["sleep_hours"])],
            "study_hours": [float(request.form["study_hours"])],
            "screen_time": [float(request.form["screen_time"])],
            "attendance": [float(request.form["attendance"])],
            "physical_activity": [float(request.form["physical_activity"])],
            "caffeine": [float(request.form["caffeine"])],
            "social": [float(request.form["social"])],
            "past_score": [float(request.form["past_score"])],
            "mood": [float(request.form["mood"])]
        }

        
        input_df = pd.DataFrame(data)

        
        input_transformed = preprocessor.transform(input_df)
        pred = model.predict(input_transformed)

        
        prediction = pred[0]

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)
