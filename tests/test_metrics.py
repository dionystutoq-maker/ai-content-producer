from core.utils.metrics import compute_metrics


def test_metrics_are_computed_from_views():
    metrics = compute_metrics(views=1000, likes=100, comments=20, saves=30, shares=10)
    assert metrics.engagement_rate == 16.0
    assert metrics.save_rate == 3.0
    assert metrics.share_rate == 1.0


def test_zero_views_gives_no_rates():
    metrics = compute_metrics(views=0, likes=10, comments=2, saves=1, shares=0)
    assert metrics.engagement_rate is None
    assert metrics.save_rate is None
    assert metrics.share_rate is None


def test_negative_input_is_clamped():
    metrics = compute_metrics(views=-5, likes=-1, comments=-2, saves=-3, shares=-4)
    assert metrics.views == 0
    assert metrics.likes == 0
