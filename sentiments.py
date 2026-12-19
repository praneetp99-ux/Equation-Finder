training_data = [
    ("i love this", "positive"),
    ("this is amazing", "positive"),
    ("i enjoy coding", "positive"),
    ("python is wonderful", "positive"),
    ("i hate this", "negative"),
    ("this is terrible", "negative"),
    ("i dislike coding", "negative"),
    ("python is boring", "negative")
]

def main():
    sentence = input("Sentence: ")
    label = input("Label: ")

    tokens(sentence)
    positive, negative = train(training_data)
    print(positive)
    print(negative)
    predict(sentence, positive, negative)

    return sentence, label

def tokens(sentence):
    return sentence.lower().split()

def train(data):
    positive = {}
    negative = {}

    for sentence, label in data:
        words = tokens(sentence)

        for word in words:
            if label == "positive":
                positive[word] = positive.get(word, 0) + 1
            else:
                negative[word] = negative.get(word, 0) + 1

        return positive, negative

def predict(sentence, positive, negative):
    positive_score = 0
    negative_score = 0

    for token in tokens(sentence):
        if token in positive:
            positive_score += 1
        if token in negative:
            negative_score += 1
        else:
            continue

    if positive_score > negative_score:
        print("positive")

    else:
        print("negative")

if __name__ == "__main__":
    main()