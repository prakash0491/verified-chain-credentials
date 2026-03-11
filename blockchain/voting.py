def vote_on_transaction(data):
    # simple validation rule
    if "name" in data and "degree" in data:
        return True
    return False