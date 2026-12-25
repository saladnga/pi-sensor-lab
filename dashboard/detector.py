from collections import deque


class BaselineDetector:
    """Flag readings that rise too far above a moving-average baseline."""

    def __init__(self, window=60, threshold=2.0):
        self.window = deque(maxlen=window)
        self.threshold = threshold

    def update(self, temp):
        """Add a reading. Return (baseline, alert)."""
        if len(self.window) < self.window.maxlen:
            self.window.append(temp)
            return None, False  # still collecting baseline
        baseline = sum(self.window) / len(self.window)
        alert = (temp - baseline) > self.threshold
        if not alert:
            self.window.append(temp)  # only learn from normal readings
        return baseline, alert
