def by_channel(sent):
    """Counts of the sent reminders, one key per channel, for the desk's weekly sheet."""
    counts = {"email": 0, "sms": 0}
    for item in sent:
        if item["channel"] in counts:
            counts[item["channel"]] += 1
    return counts
