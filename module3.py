#comparison operators
a = 10
b = 20
print(a == b) #False
print(a != b) #True
print(a > b) #False
print(a < b) #True

#what is !=?    
#The != operator is a comparison operator that checks if two values are not equal. If the values are not equal, it returns True; otherwise, it returns False. In the example above, since a (10) is not equal to b (20), the expression a != b evaluates to True.

#list of comparison operators:
# == : equal to
# != : not equal to
# > : greater than
# < : less than


#if else statements
age = 18
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")


#if else multiple conditions
age = 18
if age < 13:
    print("You are a child.")
elif age < 18:
    print("You are a teenager.")
else:
    print("You are an adult.")      

#can i change the sequence of the conditions in the if-else statement?
# Yes, you can change the sequence of the conditions in an if-else statement, but you need to ensure that the logic still makes sense. The order of the conditions matters because the first condition that evaluates to True will execute its corresponding block of code, and the rest will be skipped.
    
#age here is creating the variable right? 
#Yes, in the code snippet, `age` is a variable that is being created and assigned the value of 18. This variable is then used in the if-else statement to determine whether the person is an adult or a minor based on their age.


#ok i might ask you many questions as review is this ok 
#Yes, that's perfectly fine. Feel free to ask as many questions as you need for review!


#logic operators
a = True
b = False
print(a and b) #False
print(a or b) #True

#give me another example of logic operators
#Sure! Here's another example of logic operators using numbers:
x = 5
y = 10
print(x < 10 and y > 5) #True, because both conditions are True
print(x > 10 or y > 5) #True, because one of the conditions

#does the example above have sequence?

#what is true and false?
#In programming, True and False are Boolean values that represent the truthiness of a condition.
#True indicates that a condition is met or that a statement is correct, while False indicates that a condition is not met or that a statement is incorrect. These values are used in logical operations and

#but like how do i know if it is true or false?
#You can determine if a condition is True or False by evaluating the expression. For example, in the expression `x < 10`, if `x` is indeed less than 10,

