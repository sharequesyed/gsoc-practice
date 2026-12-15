def calculate_average(marks):
    total = sum(marks)
    count = len(marks)
    return total /count

def get_highest(marks):
    maximum = max(marks)
    return maximum  



student = {
    "name": "Shareque",
    "branch": "CSE",
    "marks" : [85,90,78,92],
    "passed": True
    
    
}

avg = calculate_average(student["marks"])
maximum = get_highest(student["marks"])
print(f"{student['name']} ({student['branch']}) ({student['passed']}) Average: {avg} Maximum marks: {maximum}")



