import numpy as np

from causal_credit.metrics import read_metrics, write_metrics


def test_write_metrics_utf8_roundtrip():
    p = write_metrics("zz_test", {"región": "Oriente", "x": np.float64(0.5), "n": np.int64(3)})
    assert read_metrics("zz_test") == {"región": "Oriente", "x": 0.5, "n": 3}
    p.unlink()
