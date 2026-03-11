def bft_consensus(votes):
    approvals = votes.count(True)
    return approvals / len(votes) >= 0.67