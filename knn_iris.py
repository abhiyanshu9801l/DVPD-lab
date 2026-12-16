
import csv
import math
from collections import Counter
def load_csv(filename):
    dataset = []
    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            features = [
                float(row["SepalLengthCm"]),
                float(row["SepalWidthCm"]),
                float(row["PetalLengthCm"]),
                float(row["PetalWidthCm"])
            ]
            label = row["Species"].strip()
            dataset.append((features, label))
    return dataset
def euclidean_distance(row1, row2):
    distance = 0
    for i in range(len(row1)):
        distance += (row1[i] - row2[i]) ** 2
    return math.sqrt(distance)
def get_neighbors(dataset, new_flower, k):
    distances = []
    for features, label in dataset:
        distance = euclidean_distance(features, new_flower)
        distances.append((distance, label))
    distances.sort(key=lambda item: item[0])
    neighbors = distances[:k]
    return [label for distance, label in neighbors]
def predict_species(dataset, new_flower, k):
    neighbors = get_neighbors(dataset, new_flower, k)
    votes = Counter(neighbors)
    return votes.most_common(1)[0][0]
filename = input("Enter CSV filename: ").strip()
dataset = load_csv(filename)
k = int(input("Enter value of k: "))
if k < 1 or k > len(dataset):
    print("Invalid value of k")
else:
    new_flower = []
    print("Enter flower measurements:")
    new_flower.append(float(input("Sepal length: ")))
    new_flower.append(float(input("Sepal width: ")))
    new_flower.append(float(input("Petal length: ")))
    new_flower.append(float(input("Petal width: ")))
    prediction = predict_species(dataset, new_flower, k)
    print("\nPredicted species:", prediction)
