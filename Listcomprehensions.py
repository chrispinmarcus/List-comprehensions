#doubles = []
#for x in range(1,11):
#    doubles.append(x * 2)
#print(doubles)

#doubles = [x * 2 for x in range(1,11)]
#triples = [y * 3 for y in range(0,10)]
#squares = [z * z for z in range(1,10)]
#print(doubles)
#print(triples)
#print(squares)

#fruits = ["apple", "orange", "banana", "coconut"]
#fruits = [fruit.upper() for fruit in fruits]
#fruits_chars = [fruit[0] for fruit in fruits]
#print(fruits_chars)
#numbers = [1,-2, 3,-4,5,-6,8,-7]
#positive_nums = [num for num in numbers if num >= 0]

#negative_nums = [num for num in numbers if num < 0]
#event_nums = [ num for num in numbers if num % 2 == 0]
#odd_nums = [num for num in numbers if num % 2 != 0]
#print(positive_nums)
#print(negative_nums)
#print(event_nums)
#print(odd_nums)

grades = [85, 42, 79, 90,56, 61, 30]
passing_grades = [grade for grade in grades if grade >= 60]
print(passing_grades)
