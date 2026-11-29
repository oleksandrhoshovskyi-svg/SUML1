from pathlib import Path

import joblib
from sklearn.datasets import load_iris

# model.joblib lives in the project root, one level above app/
MODEL_PATH = Path(__file__).resolve().parent.parent / "model.joblib"

model = joblib.load(MODEL_PATH)
CLASS_NAMES = load_iris().target_names  # ['setosa' 'versicolor' 'virginica']


def predict(features):
    """Predict the Iris species for one flower.

    features: [sepal length, sepal width, petal length, petal width] in cm,
    in the same order used during training.
    """
    if len(features) != 4:
        raise ValueError("Expected 4 features: sepal length, sepal width, petal length, petal width")

    # predict() expects a collection of samples, so wrap the one flower in an outer list
    label = model.predict([list(features)])[0]
    return str(CLASS_NAMES[label]).capitalize()
