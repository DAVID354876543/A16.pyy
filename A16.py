empty_list = []
print(empty_list)
 

marks = [85, 72, 90, 66, 78]
print("Student Marks:", marks)

sample_marks = [10, 20, 30] * 2
print("Repeated Sample Marks:", sample_marks)
 
print("The number of marks is:", len(marks))

print("The first mark is:", marks[0])
print("The last mark is:", marks[-1])

first_three_marks = marks[0:3]
print("The first three marks are:", first_three_marks)

reversed_marks = marks[::-1]
print("The reversed marks are:", reversed_marks)

def match_marks(mark_list):
    count = 0
    matched_marks = []
 
    for mark in mark_list:
        mark_text = str(mark)
 
        if len(mark_text) > 1 and mark_text[0] == mark_text[-1]:
            count += 1
            matched_marks.append(mark)
 
    print("The marks with first and last digit same are:", matched_marks)
    return count
 
same_digit_count = match_marks([88, 72, 99, 65, 77])
print("The number of matching marks is:", same_digit_count)

total = 0
 
for mark in marks:
    total += mark
 
average = total / len(marks)
 
print("The sum of marks is:", total)
print("The average marks is:", average)

marks.sort()
 
print("The smallest mark is:", marks[0])
print("The largest mark is:", marks[-1])
 
print("")
print("======================STUDENT MARKS LIST ANALYZER=====================")
print("The sorted marks are:", marks)
print("he total marks are:", total)
print("The average marks are:", average)
print("The lowest mark is:", marks[0])
print("The highest mark is:", marks[-1])
print("=======================================================================")
