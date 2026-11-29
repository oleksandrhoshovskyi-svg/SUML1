from app.predict import predict


def test_prediction_returns_valid_class():
    features = [5.1, 3.5, 1.4, 0.2]
    result = predict(features)
    # predict() returns a capitalized species name, not a numeric class ID
    assert result in {"Setosa", "Versicolor", "Virginica"}
