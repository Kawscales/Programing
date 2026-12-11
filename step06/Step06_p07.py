scores = [85, 62, 90, 74, 55, 88, 91]
passing_grade = 70

passed_count = sum(1 for score in scores if score >= passing_grade)
total_scores = len(scores)

print(f"{passed_count} of {total_scores} scores are passing.")