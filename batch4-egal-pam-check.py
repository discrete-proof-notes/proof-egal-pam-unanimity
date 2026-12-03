from itertools import combinations


def partitions(n, prefix=(0,)):
    if len(prefix) == n:
        yield prefix
    else:
        for x in range(max(prefix) + 2):
            yield from partitions(n, prefix + (x,))


def score(vote, decision):
    total = 0
    for i, j in combinations(range(len(vote)), 2):
        same = decision[i] == decision[j]
        agree = vote[i] == vote[j]
        total += 1 if same == agree else -int(same)
    return total


if __name__ == "__main__":
    votes = ["00000", "00001", "00110"]
    outcomes = [(q, tuple(score(v, q) for v in votes)) for q in partitions(5)]
    assert len(outcomes) == 52
    best = max(min(s) for _, s in outcomes)
    obedient = max(min(s) for q, s in outcomes if q[0] == q[1])
    winners = {''.join(map(str, q)): s for q, s in outcomes if min(s) == best}
    assert (best, obedient) == (4, 3)
    assert winners == {"01001": (4, 5, 4), "01110": (4, 5, 4)}
    assert [score(v, "001111") for v in ("000000", "000111")] == [7, 7]
    print(best, obedient, winners)
