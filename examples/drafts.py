"""Simulate retries without sending anything."""
def prepare(records, key, text):
    if key not in records:
        records[key] = text
        return "created"
    return "recovered" if records[key] == text else "review"


if __name__ == "__main__":
    for initial in ("Room 12", None, "Room 14"):
        drafts = {}
        if initial:
            prepare(drafts, "OF-17", initial)
        print(prepare(drafts, "OF-17", "Room 12"), drafts)
        assert drafts == {"OF-17": initial or "Room 12"}
