scores = [2, 3, 4, 6, 6, 5]
unique_scores = set(scores)
unique_scores.remove(max(unique_scores))
runner_up = max(unique_scores)
print(runner_up)
