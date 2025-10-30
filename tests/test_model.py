from ai.predictor import OnlinePredictor

def test_predictor_range():
    p = OnlinePredictor()
    score = p.fuse({"velocity":0.5,"top10_share":0.3},{"polarity":0.2,"buzz":0.6})
    assert 0.0 <= score <= 1.0
