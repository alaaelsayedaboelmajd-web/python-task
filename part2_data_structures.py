
def calculate_average_score(scores_dict):
    for name, score in scores_dict.items():
        try:
            total += float(score)  
            count += 1
        except (ValueError, TypeError):
            print(f"Skipping {name}: '{score}' is not a valid score")
    if count == 0:
        return None 
    return total / count
students = {"Hana": 90, "Ahmed": 85, "Menna": "Absent", "Ali": 70}
average = calculate_average_score(students)
if average is None:
    print("No valid scores to calculate an average.")
else:
    print(f"Average score of present students: {average:.2f}")
print(calculate_average_score({})) 
print(calculate_average_score({"A": "Absent", "B": None}))  
print(calculate_average_score({"A": 50, "B": 100}))  
