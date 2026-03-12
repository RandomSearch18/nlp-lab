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
}

not_words = re.compile(r"\W+")


def classify_review(text):

    words = re.split(not_words, text.lower())

    pos_score = 0
    neg_score = 0

    for w in words:
        if w in positive_keywords:
            pos_score += 1
        if w in negative_keywords:
            neg_score += 1

    if pos_score > neg_score:
        return "positive"
    elif neg_score > pos_score:
        return "negative"
    else:
        return "neutral"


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

evaluate(reviews)
