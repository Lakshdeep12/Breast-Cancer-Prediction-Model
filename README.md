# Breast Cancer Prediction Model

A Flask web application that uses a pre-trained machine learning model to classify breast cancer measurements. The application accepts 31 numeric values and returns a prediction through a simple browser interface.

> **Medical disclaimer:** This project is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment.

## Features

- Flask-based web interface
- Pre-trained scikit-learn classification model
- Input validation for numeric values and feature count
- Responsive Bootstrap interface
- Clear error messages for invalid submissions

## Project Structure

```text
BreastCancerPrediction/
├── backend/
│   ├── app.py                # Flask application and prediction route
│   ├── index.html            # Web interface
│   └── requirements.txt      # Python dependencies
├── MLModel/
│   ├── dataset/
│   │   └── breast-cancer.csv # Dataset used for model development
│   └── model/
│       └── model.pkl          # Pre-trained model
├── static/                   # Images used by the interface
├── LICENSE
└── README.md
```

## Requirements

- Python 3.9 or newer
- pip

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Lakshdeep12/Breast-Cancer-Prediction-Model.git
   cd Breast-Cancer-Prediction-Model
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```

## Running the Application

From the repository root, run:

```bash
python backend/app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Using the Predictor

Enter 31 comma-separated numeric values in the input box. The values must follow the dataset order, including `id` and excluding `diagnosis`:

1. `id`
2. `radius_mean`
3. `texture_mean`
4. `perimeter_mean`
5. `area_mean`
6. `smoothness_mean`
7. `compactness_mean`
8. `concavity_mean`
9. `concave points_mean`
10. `symmetry_mean`
11. `fractal_dimension_mean`
12. `radius_se`
13. `texture_se`
14. `perimeter_se`
15. `area_se`
16. `smoothness_se`
17. `compactness_se`
18. `concavity_se`
19. `concave points_se`
20. `symmetry_se`
21. `fractal_dimension_se`
22. `radius_worst`
23. `texture_worst`
24. `perimeter_worst`
25. `area_worst`
26. `smoothness_worst`
27. `compactness_worst`
28. `concavity_worst`
29. `concave points_worst`
30. `symmetry_worst`
31. `fractal_dimension_worst`

The application validates the input and displays either a cancer or non-cancer result.

## Model

The application loads `MLModel/model/model.pkl` at startup and sends the submitted values to the model for prediction. The model expects exactly 31 input values.

## License

This project is licensed under the [MIT License](LICENSE).
