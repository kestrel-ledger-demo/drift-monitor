def confirmed(alarm_day, disputes, usual, low=2, high=5, min_count=30):
    """Disputes 2 to 5 days after an alarm against the usual count for that window: a weak label for the alarm.
    Too few disputes (a small processor) can neither confirm nor clear it."""
    n = sum(disputes.get(alarm_day + d, 0) for d in range(low, high + 1))
    base = sum(usual.get(alarm_day + d, 0) for d in range(low, high + 1))
    if n < min_count:
        return None
    return n > 2 * base
