"""Evaluate ranked document/page IDs against human relevance judgments."""
import math

def score(ranked, relevant, k=5):
    if k < 1 or not relevant:
        raise ValueError("positive k and nonempty relevance set required")
    relevant = set(relevant)
    unique = list(dict.fromkeys(ranked))[:k]
    hits = [int(item in relevant) for item in unique]
    dcg = sum(hit / math.log2(i+2) for i, hit in enumerate(hits))
    ideal = sum(1 / math.log2(i+2) for i in range(min(k, len(relevant))))
    return {"precision": sum(hits)/k, "recall": sum(hits)/len(relevant),
            "mrr": next((1/(i+1) for i, h in enumerate(hits) if h), 0),
            "ndcg": dcg/ideal}

if __name__ == "__main__":
    result = score(["p2", "p2", "p1"], {"p1"}, 2)
    assert result["precision"] == 0.5 and result["mrr"] == 0.5
    assert score([], {"p1"})["recall"] == 0
    print("Synthetic ranking checks passed")
