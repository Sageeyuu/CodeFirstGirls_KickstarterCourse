#string formatting - format()
age = 15
name = "Alice"
print("My name is {} and I am {} years old.".format(name, age))

#string formatting - fstrings
print(f"My name is {name} and I am {age} years old.")

#when you format strings, make sure to print(), and inside the string use {} to indicate where you want to insert the variable. You can also perform calculations inside the {}.
print(f"5+3 = {5+3}")


#creating list
list1 = [1, 2, 3, 4, 5]
print(list1)

#adding items to a list
list1.extend([56,98,45])
print(list1)

#syntax is list_name.append(item) to add a single item to the end of the list
list1.append(100)
print(list1)

#append works the same way as extend, but it only adds one item at a time. If you want to add multiple items, use extend instead.

#remove items from a list
list1.remove(3)
print(list1)

#slicing a list
print(list1[2:5]) #prints items from index 2 to index 4

#what is index?
#Index is the position of an item in a list, starting from 0.   
#why does index start from 0?
#Index starts from 0 because it is a convention in programming languages. It allows for easier
#why the command 2:5 prints items from index 2 to index 4?
#The command 2:5 prints items from index 2 to index 4 because the second number in the slice (5) is exclusive, meaning it is not included in the output.


#slicing
print(list1[1:6]) 


#thank you i understand it now 

print(list1[2]) #prints every second item in the list

mylist=[2,4,6,8,10]
print(mylist[2])
