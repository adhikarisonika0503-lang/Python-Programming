#1
# for i in range(1,6):
#     if i% 2 ==0:
#         print('Numebr', num is even)
#     else:
#         print('Number', num is odd)


#2
# tickers = ["AA", "BB", "TT", "AA", "BB", "AA"]
# frequency = {}
# for ticker in tickers:
#     frequency[ticker] = frequency.get(ticker, 0) + 1
# print(frequency)


#3
# logs = [('R01', 15), ('R02', 18)]
# for roll, score in logs:
#     if score >= 16:
#         print(score)


#4
# prices = {'tea': 50, 'bread': 90}
# cart = ['tea', 'butter', 'bread']
# subtotal = 0
# missing = []
# for item in cart:
#     if item in prices:
#         subtotal += prices[item]
#     else:
#         missing.append(item)
# print("Subtotal:", subtotal)
# print("Missing items:", missing)


#5
# list = [10,20,30,40]
# total = 0
# for num in list:
#     total += num
#     print("Added", num, "Running total is", total)
# print("Total sum:", total)


#6
# student_names = ["Ram", "Hari", "Sita"]
# print("Email Greeetings Generated")
# for name in student_names:
#     print(f'Hi[Name], your course approval is ready!')



#7
# pages = [45, 30, 50, 40]
# print("Book Chapter Summary")
# for number, count in enumerate(pages, start=1):
#     print(f"Chapter {number} has {count} pages."))


#8
# list1 = [10, 20, 10, 30, 10, 40, 50]
# target = 10
# count = 0
# for number in list1:
#     if number == target:
#         count += 1
# print("Frequency of", target, "is", count)



#9
# number = 11
# print("Multiplication Table of", number)
# for i in range (1, 11):
#     print(number, "x", i, "=", number * i)



# #10
# lst = [3, 2, 1, 4, 5]
# lst.reverse()
# print(lst)




#11
# even_sum = 0
# odd_sum = 0
# for i in range(1, 101):
#     if i % 2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i
# print("Sum of even numbers:", even_sum)
# print("Sum of odd numbers:", odd_sum)





#12
# lst = [1, 2, 3, 4]
# print(lst[0], lst[3])



# #13
# string = input("Enter a string: ")
# result = ""
# for char in string:
#     if char.lower() not in "aeiou":
#         result += char
# print("String without vowels:", result)



#14
# sentence = "Loops are Fun"
# vowels = 0
# consonants = 0
# for char in sentence.lower():
#     if char.isalpha():
#         if char in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
# print("Vowels:", vowels)
# print("Consonants:", consonants)



#15
# numbers = [1,2,3,4,5]
# odd = []
# even = []
# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)
# print('odd_number', odd)
# print('even_number', even)


#16
# total = 0
# for i in range(3, 100):
#     if i % 3 == 0 or i % 5 == 0:
#         total += i
# print("Sum of multiples of 3 or 5:", total)



#17
# lst = [1, 2, 3, 4, "a", "b"]
# numbers = []
# strings = []
# for item in lst:
#     if type(item) == int:
#         numbers.append(item)
#     elif type(item) == str:
#         strings.append(item)
# print("Integer list:", numbers)
# print("String list:", strings)



#18
# string = input("Enter a string: ")
# digits = 0
# letters = 0
# for char in string:
#     if char.isdigit():
#         digits += 1
#     elif char.isalpha():
#         letters += 1
# print("Digits:", digits)
# print("Letters:", letters)


#19
# for i in range(3):
#     username = input("Enter username: ")
#     pin = int(input("Enter PIN: "))
#     if username == "ram" and pin == 123:
#         print("Login successful")
#         break
#     else:
#         print("Wrong username or PIN")
#         print("Remaining attempts:", 2 - i)
# else:
#     print("Account blocked")


#20
# number = int(input('Enter a number:'))
# if number % 2 ==0:
#   print(numebr, 'is even')
# else:
#     print(number,  'is odd')


#21
# number = int(input('Enter a number:'))
# factorial = 1
# for i in range(1, number + 1):
#     factorial *= 1
# print("Factorial of", number, "is:", factorial)


#22
# lst = [1,2,3,4]
# print(lst[0:2])

#23
# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# total = 0
# for i in range(start, end + 1):
#     if i % 2 != 0:
#         total += i
# print("Sum of odd numbers:", total)


#24
# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# total = 0
# for i in range(start, end + 1):
#     if i % 2 == 0:
#         total += i
# print("Sum of even numbers:", total)


#25
# a = input("Enter a string: ")
# count = 0
# for i in a:
#     if i == " ":
#         count += 1
# print("Number of spaces:", count)


#26
# lst = [1, 2, 3, 4]
# new_list = []
# for i in lst:
#     new_list.append(i ** 3)
# print(new_list)



#27
# a = "programming"
# print(a[::-1])


#28
# for i in range(50):
#     print(i)
#     if i == 7:
#         break


#29
# a = "hello"
# for i in a:
#     print(i)



#30
# a = ["ram", "shyam"]
# for i in a:
#     print("Hello!" + i)


#31
# for i in range(105, 0, -7):
#     print(i, end=" ")



#32
# lst = [1, 2, 3, 4]
# new_list = []
# for i in lst:
#     new_list.append(i ** 2)
# print(new_list)


#33
# lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
# new_list = []
# for i in lst1:
#     if i > 0:
#         new_list.append(i)
# print(new_list)



#34
# lst = [0, 1, 2, 3, 4, 5, 6]
# for i in lst:
#     if i == 3 or i == 6:
#         continue
#     print(i, end=" ")



#35
bad_chars = [';', ':', '!', '*']
string = "py;th* o:n ! ;py * t*h:o !n"
new_string = ""
for i in string:
    if i not in bad_chars and i != " ":
        new_string += i
print(new_string)
