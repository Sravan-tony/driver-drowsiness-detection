"""Pure state machine: feed (time, ear, mar) samples, get alerts. No camera needed, so it is unit-testable."""
from dataclasses import dataclass, field


@dataclass
class DrowsinessMonitor:
    ear_threshold: float = 0.21
    closed_seconds: float = 1.5
    mar_threshold: float = 0.6
    yawn_limit: int = 3
    yawn_window_s: float = 300.0
    _closed_since: float | None = None
    _yawning: bool = False
    _yawn_times: list = field(default_factory=list)

    def update(self, t: float, ear: float, mar: float) -> str | None:
        """Returns 'eyes_closed', 'yawning' or None."""
        if mar > self.mar_threshold and not self._yawning:
            self._yawn_times.append(t)
        self._yawning = mar > self.mar_threshold
        self._yawn_times = [y for y in self._yawn_times if t - y <= self.yawn_window_s]

        if ear < self.ear_threshold:
            if self._closed_since is None:
                self._closed_since = t
            if t - self._closed_since >= self.closed_seconds:
                return "eyes_closed"
        else:
            self._closed_since = None

        if len(self._yawn_times) >= self.yawn_limit:
            return "yawning"
        return None

    @property
    def yawns(self) -> int:
        return len(self._yawn_times)
