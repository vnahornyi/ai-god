def save_channel(patient, channel):
    if channel not in ("email", "sms"):
        raise ValueError(f"unknown channel: {channel}")
    return {**patient, "channel": channel}
