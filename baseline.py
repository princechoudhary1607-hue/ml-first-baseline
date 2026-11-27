scores = [72, 85, 90, 68, 80]
average_score = sum(scores) / len(scores)

predictions = [average_score for _ in scores]
mae = sum(abs(actual - pred) for actual, pred in zip(scores, predictions)) / len(scores)

print(f"Baseline prediction: {average_score:.2f}")
print(f"Baseline MAE: {mae:.2f}")
