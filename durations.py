"""Audible duration conversion without discarding the original duration text."""

import math
import re


_DURATION = re.compile(
    r"(?:(?P<hours>[0-9]+)\s*(?:hrs?|hours?)"
    r"(?:\s+(?:and\s+)?(?P<minutes>[0-9]+)\s*(?:mins?|minutes?))?"
    r"|(?P<minutes_only>[0-9]+)\s*(?:mins?|minutes?))",
    re.IGNORECASE,
)


def convert_time_to_minutes(duration: str | float | None) -> int | None:
    """Parse hour/minute tokens; missing text/NaN stays unknown, invalid text raises ValueError."""
    if duration is None or isinstance(duration, float) and math.isnan(duration):
        return None
    if not isinstance(duration, str):
        raise ValueError(f"Invalid duration: {duration!r}; expected hour/minute text")
    text = duration.strip()
    if not text:
        return None
    match = _DURATION.fullmatch(text)
    if match is None:
        raise ValueError(f"Unrecognized duration: {duration!r}")
    hours = int(match.group("hours") or 0)
    minutes = int(match.group("minutes") or match.group("minutes_only") or 0)
    return hours * 60 + minutes
