names = []
marks = []

for i in range(10):
    name = input("Enter student name: ")
    mark = float(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

topper_marks = max(marks)
lowest_marks = min(marks)
average = sum(marks) / len(marks)

topper_index = marks.index(topper_marks)
lowest_index = marks.index(lowest_marks)

above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

print("\n----- Student Analysis -----")
print("Topper:", names[topper_index])
print("Highest Marks:", topper_marks)
print("Lowest Scorer:", names[lowest_index])
print("Lowest Marks:", lowest_marks)
print("Class Average:", average)
print("Students Above Average:", above_average)
