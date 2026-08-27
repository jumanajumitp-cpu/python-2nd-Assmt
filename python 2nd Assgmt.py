#1. List Creation:

#a. Create a list named age_list with five integer elements. For eg., [24, 25, 26, 27, 28]
age_list = [24,25,26,27,28]
print(age_list)
#b. Create a list named name_list with five string elements.
name_list = ["anu","meera","riya","diya","sara"]

#2. List Operations / Modifications:

#a. Append the string "Yazhini" to name_list.
name_list.append("Yazhini")
print(name_list)
#b. Insert the element 30 at index 2 in age_list.
age_list.insert(2,30)
print(age_list)
#c. Remove the string "Yazhini" from name_list.
name_list.remove("Yazhini")
print(name_list)
#d. Pop the last element from age_list.
age_list.pop()
print(age_list)
#e. Extend the age_list with additional ages [29, 30, 26].
age_list.extend([29, 30, 26])
print(age_list)
#f. Sort age_list in descending order.
age_list.sort(reverse=True)
print(age_list)
#g. Find Max age, Min age and sum of all ages from age_list.
print("Maximum Age", max(age_list))
print("Minimum Age", min(age_list))
print("Sum of age", sum(age_list))
print(age_list)

#3. Accessing List Elements:

#a. Print the first element of name_list.
print(name_list[0])
#b. Print the last element of name_list.
print(name_list[-1])
#c. Print the elements from index 2 to index 4 in name_list.
print(name_list[2:5])
#d. Print the elements of name_list in reverse order.
print(name_list[::-1])

#Dictionary
#a. Create a dictionary named student_marks that maps the names of five
#students to their marks (use scale of from 0 to 100).
student_marks = {"Anu":75,"Meera":88,"Riya":92,"Diya":67,"Sara":81}
print(student_marks)
#b. Access and print the mark of a specific student, of your choice.
print(student_marks["Riya"])
#c. Add a new student "Janani" with a mark of 80 to the student_marks dictionary.
student_marks["janani"] = 80
print(student_marks)
#d. Update the mark of any one older student to 82.
student_marks["anu"] = 82
print(student_marks)
#e. Use the keys(), values(), and items() methods to print all keys, values, and
#key-value pairs in the student_marks dictionary.
print(student_marks.keys())
print(student_marks.values())
print(student_marks.items())

#Sets
#a. Create a set called my_set with following values:
my_set = {'a','e','i','o','u','a','a','i'}
print(my_set)
#Analyse the output and provide explanation for the same.
#Because set does not allow duplicate values
#b. Attempt to change the value of my_set[4] = 's'. If code throws an error, provide
#an explanation.
#my_set[4] = 's'  #TypeError: 'set' object does not support item assignment
#set does not support indexing like a list
#c. Create two sets:

set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}
#d. Compute and print the union and intersection of set1 and set2.
union_set = set1.union(set2)
print(union_set)
intersection_set = set1.intersection(set2)
print(intersection_set)

#Operators & Conditional Statements : (IF, ELIF, ELSE)

#1. Prompt user for Input. Score range should be from 0 to 10 (both inclusive).

score = float(input("Enter your score (0 to 10): "))
if score < 0 or score > 10:
    print("Invalid score. Please enter a score between 0 and 10.")
elif score > 7:
    print("Above Average: Excellent performance! Keep up the good work.")
elif score >= 4:
    print("Average: Good effort! Keep practicing, there's room for improvement.")
else:
    print("Below Average: Need to improve your performance. Consistent practice will lead to better results.")
