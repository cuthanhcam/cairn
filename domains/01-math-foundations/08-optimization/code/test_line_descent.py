import pytest
from line_descent import descend, main

FEATURES = (-1.0, 0.0, 1.0, 2.0)
TARGETS = (0.0, 2.0, 2.0, 5.0)


def test_first_step_uses_both_gradients_at_the_initial_point():
    initial, first = descend(FEATURES, TARGETS, rate=0.2, steps=1)
    assert initial.loss == pytest.approx(8.25)
    assert (first.intercept, first.slope, first.loss) == pytest.approx((0.9, 1.2, 1.05))


def test_descent_reaches_the_direct_fit_on_the_unscaled_features():
    history = descend(FEATURES, TARGETS, rate=0.2, steps=80)
    assert all(
        next_state.loss <= state.loss + 1e-12 for state, next_state in zip(history, history[1:])
    )
    assert history[-1] == pytest.approx((1.5, 1.5, 0.375))


def test_rescaling_preserves_the_fit_but_requires_a_smaller_step():
    features = tuple(10 * value for value in FEATURES)
    large_step = descend(features, TARGETS, rate=0.2, steps=6)
    small_step = descend(features, TARGETS, rate=0.005, steps=800)
    assert large_step[-1].loss > 100 * large_step[0].loss
    assert small_step[-1].loss == pytest.approx(0.375, abs=1e-5)
    assert small_step[-1].slope * 10 == pytest.approx(1.5, abs=1e-3)


def test_demo_runs_with_the_shared_dataset(monkeypatch):
    monkeypatch.setattr("sys.argv", ["line_descent.py"])
    main()


@pytest.mark.parametrize(("rate", "steps"), [(0.0, 1), (float("nan"), 1), (0.2, -1)])
def test_rejects_invalid_step_controls(rate, steps):
    with pytest.raises(ValueError):
        descend(FEATURES, TARGETS, rate, steps)
