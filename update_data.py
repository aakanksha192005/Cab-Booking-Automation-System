import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression


def load_intents(json_file="data.json"):
    with open(json_file, "r") as f:
        data = json.load(f)
    return data

def prepare_training_data(data):
    texts = []
    labels = []
    for intent in data["queries"]:
        for pattern in intent["patterns"]:
            texts.append(pattern.lower())
            labels.append(intent["tag"])
    return texts, labels

def train_model(texts, labels):
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(texts)
    model = LogisticRegression()
    model.fit(X, labels)
    return vectorizer, model


def read_new_inputs(filename="new_data.txt"):
    try:
        with open(filename, "r") as f:
            lines = f.read().splitlines()
        return lines
    except FileNotFoundError:
        return []


def update_json_with_predictions(new_lines, json_data, vectorizer, model):
    for line in new_lines:
        line_lower = line.lower()
        X_new = vectorizer.transform([line_lower])
        predicted_tag = model.predict(X_new)[0]

        for intent in json_data["queries"]:
            if intent["tag"] == predicted_tag:
                if line not in intent["patterns"]:
                    intent["patterns"].append(line)
                    # print(f"Added to '{predicted_tag}': {line}")
                #else:
                    # print(f"Already exists in '{predicted_tag}': {line}")
                break




def save_json(data, file="data.json"):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


def clear_file(file="new_data.txt"):
    with open(file, "w") as f:
        f.write("")





def update_main():
    json_file = "data.json"
    new_data_file = "new_data.txt"

    data = load_intents(json_file)
    texts, labels = prepare_training_data(data)

   
    vectorizer, model = train_model(texts, labels)


    new_lines = read_new_inputs(new_data_file)
    if not new_lines:
        # print("No new lines found in new_data.txt.")
        return

    update_json_with_predictions(new_lines, data, vectorizer, model)


    save_json(data, json_file)
    # print("data.json updated successfully!")

    clear_file(new_data_file)

update_main()