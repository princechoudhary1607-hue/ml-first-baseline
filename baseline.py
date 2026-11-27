import csv

scores = []
with open("scores.csv", mode="r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        scores.append(float(row["scores"]))

# 80/20 Train-Test Split (fit on train, evaluate on unseen test)
split_idx = int(len(scores) * 0.8)
train_scores = scores[:split_idx]
test_scores = scores[split_idx:]

# 1. Mean Baseline
mean_pred = sum(train_scores) / len(train_scores)
mean_mae = sum(abs(y - mean_pred) for y in test_scores) / len(test_scores)

# 2. Median Baseline
sorted_train = sorted(train_scores)
mid = len(sorted_train) // 2
median_pred = (
    sorted_train[mid]
    if len(sorted_train) % 2 != 0
    else (sorted_train[mid - 1] + sorted_train[mid]) / 2
)
median_mae = sum(abs(y - median_pred) for y in test_scores) / len(test_scores)

print(f"Train size: {len(train_scores)} | Test size: {len(test_scores)}")
print(f"Mean Baseline   -> Prediction: {mean_pred:.2f} | Test MAE: {mean_mae:.2f}")
print(f"Median Baseline -> Prediction: {median_pred:.2f} | Test MAE: {median_mae:.2f}")
