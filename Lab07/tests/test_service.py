from api.service import predict_price

def test_prediction_is_nonnegative_number():
    value = predict_price(2014, 85000, "Civic", "Petrol")
    assert isinstance(value, float)
    assert value >= 0
