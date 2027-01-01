import pytest
from bayes_alert import update_after_alert


@pytest.mark.parametrize(
    ("prior", "all_alerts", "defect_alerts"), [(0.02, 964, 180), (0.1, 1620, 900)]
)
def test_update_matches_population_table(prior, all_alerts, defect_alerts):
    evidence, posterior = update_after_alert(prior, 0.9, 0.08)
    assert evidence == pytest.approx(all_alerts / 10000)
    assert posterior == pytest.approx(defect_alerts / all_alerts)


def test_equal_alert_rates_leave_prior_unchanged():
    evidence, posterior = update_after_alert(0.2, 0.35, 0.35)
    assert evidence == pytest.approx(0.35)
    assert posterior == pytest.approx(0.2)


def test_positive_alert_with_no_false_positives_certifies_defect_under_model():
    _, posterior = update_after_alert(0.02, 0.9, 0.0)
    assert posterior == 1.0


def test_conditional_is_undefined_if_alert_is_impossible():
    with pytest.raises(ValueError, match="positive alert probability"):
        update_after_alert(0.0, 0.9, 0.0)


@pytest.mark.parametrize("rates", [(-0.1, 0.9, 0.08), (0.02, 1.2, 0.08), (0.02, 0.9, float("nan"))])
def test_rejects_invalid_probabilities(rates):
    with pytest.raises(ValueError, match="between 0 and 1"):
        update_after_alert(*rates)
