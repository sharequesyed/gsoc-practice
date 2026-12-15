from math_utils import calculate_average, get_highest

student = {
    "name": "Shareque",
    "branch": "CSE",
    "marks": [85, 90, 78, 92],
    "passed": True
}

avg = calculate_average(student["marks"])
highest = get_highest(student["marks"])
print(f"{student['name']} | Avg: {avg} | Highest: {highest}")