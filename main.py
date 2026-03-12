import json
import re
from typing import Literal, TypedDict


class Review(TypedDict):
    review: str
    label: Literal["positive", "negative"]


def load_reviews(filename) -> list[Review]:
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


positive_keywords = {
    "good",
    "great",
    "amazing",
    "excellent",
    "fantastic",
    "love",
    "enjoyed",
    "wonderful",
    "french",
    "masterpiece",
    "everything",
    "little",
    "pure",
    "copy",
    "success",
    "simple",
    "including",
    "david",
    *{"friend", "friends"},
    "short",
    "positive",
}

negative_keywords = {
    "bad",
    "terrible",
    "boring",
    "awful",
    "hate",
    "poor",
    "worst",
    "disappointing",
    "nothing",
    "no",
    "ok",
    "cheap",
    "silly",
    "annoying",
    "unfortunately",
    "anything",
    *{"cliché", "clichéd", "cliche", "cliched"},
    "sex",
    "failed",
    *{"disappointing", "disappointed"},
    "weird",
    "killed",
    # *{"pornographic", "porn", "porno"},
    # "Nazi",
    *{"1"},
    *{"0", "zero"},
    "stop",
}

not_words = re.compile(r"[^\w\d]+")


def classify_review(text: str):
    normalised_text = text.lower()
    words = re.split(not_words, normalised_text)

    score = 0

    # bangs = normalised_text.count("!")
    # if bangs > 2:
    #     score += 1
    # if normalised_text.count("'") >= 2:
    #     score -= 10

    for w in words:
        if w in positive_keywords:
            score += 1
        if w in negative_keywords:
            score -= 1

    if score > 0:
        return "positive"
    if score < 0:
        return "negative"

    # Tie break
    return "positive"


def evaluate(data):

    correct = 0
    total = 0

    for item in data:
        text = item["review"]
        true_label = item["label"]

        predicted = classify_review(text)

        if predicted == true_label:
            correct += 1

        total += 1

    accuracy = correct / total

    print("Total reviews:", total)
    print("Correct predictions:", correct)
    print("Accuracy:", round(accuracy, 3))


reviews = load_reviews("movie_reviews.json")

# print("\n".join([r["review"] for r in reviews]))
# pos_lens = 0
# neg_lens = 0
# total_lens = 0
# for r in reviews:
#     total_lens += len(r["review"])
#     if r["label"] == "positive":
#         pos_lens += len(r["review"])
#     else:
#         neg_lens += len(r["review"])
# print(pos_lens / 25_000)
# print(neg_lens / 25_000)
# print(total_lens / 25_000)

evaluate(reviews)
