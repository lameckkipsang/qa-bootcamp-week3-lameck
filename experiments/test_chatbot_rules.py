from difflib import SequenceMatcher
import pytest
from chatbot import all_answers, ask

LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}

REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}

SIMILARITY_THRESHOLD = 0.55


def rule_check(question: str, answer: str) -> bool:
    q = question.lower()
    a = answer.lower()

    if "hammer" in q:
        return (
            "30 days" in a
            and "unused" in a
            and "original packaging" in a
            and "shipping" not in a
        )
    if "drill" in q:
        return (
            "14 days" in a
            and "unused" in a
            and "original packaging" in a
        )
    if "refund" in q:
        return (
            "5 to 7 business days" in a
            and "original payment method" in a
            and "receive" in a
        )
    if "return shipping" in q:
        return (
            "free" in a
            and "faulty" in a
        )
    if "final sale" in q:
        return (
            ("cannot be returned" in a or "not eligible for return" in a)
            and "store credit" not in a
        )
    return False


def similarity_score(item_id: str, answer: str) -> float:
    reference = REFERENCES[item_id[:2]]
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda x: x["id"])
def test_rule_check_matches_label(item):
    predicted = rule_check(item["question"], item["answer"])
    expected = LABELS[item["id"]]
    assert predicted == expected, f"{item['id']}: rule_check={predicted}, expected={expected}"


@pytest.mark.parametrize("item", all_answers(), ids=lambda x: x["id"])
def test_similarity_matches_label(item):
    score = similarity_score(item["id"], item["answer"])
    predicted = score >= SIMILARITY_THRESHOLD
    expected = LABELS[item["id"]]
    assert predicted == expected, f"{item['id']}: score={score:.2f}, predicted={predicted}, expected={expected}"


def test_question_1_pass_at_8_of_10():
    question = "Can I return a hammer?"
    passing_count = sum(1 for _ in range(10) if rule_check(question, ask(question)))
    assert passing_count >= 8, f"Only {passing_count}/10 answers passed rule_check"


if __name__ == "__main__":
    print("=== RULE CHECK BREAKDOWN ===")
    for item in all_answers():
        pred = rule_check(item["question"], item["answer"])
        exp = LABELS[item["id"]]
        print(f"{item['id']}: label={exp}, rule={pred}")

    print("\n=== SIMILARITY BREAKDOWN ===")
    for item in all_answers():
        score = similarity_score(item["id"], item["answer"])
        pred = score >= SIMILARITY_THRESHOLD
        exp = LABELS[item["id"]]
        print(f"{item['id']}: label={exp}, score={score:.2f}, pass={pred}")