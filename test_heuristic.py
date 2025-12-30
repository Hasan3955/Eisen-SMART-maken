from smart_agent import SmartAgent


def test_adds_measure_and_timebound():
    a = SmartAgent()
    out = a._smartify_heuristic('Increase website traffic')
    assert 'by' in out or '%' in out or 'measurable' in out
    assert 'within' in out or 'months' in out or 'Ensure' in out


def test_batch_basic():
    a = SmartAgent()
    items = ['Improve customer onboarding', '']
    res = a.smartify_batch(items)
    assert len(res) == 1
