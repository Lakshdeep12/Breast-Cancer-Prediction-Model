from pathlib import Path
import pickle

import numpy as np
from flask import Flask, render_template, request

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BACKEND_DIR.parent
MODEL_PATH = PROJECT_DIR / 'MLModel' / 'model' / 'model.pkl'

app = Flask(
    __name__,
    template_folder=str(BACKEND_DIR),
    static_folder=str(PROJECT_DIR / 'static'),
)

with MODEL_PATH.open('rb') as model_file:
    model = pickle.load(model_file)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    raw_features = request.form.get('feature', '')

    try:
        features = [float(value.strip()) for value in raw_features.split(',')]
    except ValueError:
        return render_template(
            'index.html',
            error='Please enter comma-separated numeric features.',
        ), 400

    expected_features = getattr(model, 'n_features_in_', 31)
    if len(features) != expected_features:
        return render_template(
            'index.html',
            error=f'Please enter exactly {expected_features} comma-separated features.',
        ), 400

    np_features = np.asarray(features, dtype=np.float32).reshape(1, -1)
    prediction = model.predict(np_features)[0]
    message = ['Cancrouse' if prediction == 1 else 'Not Cancrouse']
    return render_template('index.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)