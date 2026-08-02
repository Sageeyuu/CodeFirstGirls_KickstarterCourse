#For loops

loop = 0
for i in range(5):
    loop += 1
    print("Loop iteration:", loop)  



#while loops
count = 0
while count < 20:
    print("Count:", count)
    count += 1

#it seems like you are learning about loops in Python!
#yes but the commands above looks similar i don't understand the difference between for and while loops. Can you explain it to me?
#Certainly! Both for loops and while loops are used to repeat a block of code multiple times but they have different use cases and structures:

#what is the difference between for and while loops?
#1. For Loops:
#- A for loop is used when you know beforehand how many times you want to execute a block of code. It iterates over a sequence (like a list, tuple, or range) and executes the block of code for each item in that sequence.
#- Example: In the code snippet you provided, the for loop iterates 5 times (from 0 to 4) and prints the loop iteration number.                                      


for i in range(5):
    print(i)

#stop for loop early?
for i in range(5):
    if i == 3:
        break
    print(i)



i=5
while i > 0:
    i -= 2
    print(i)

#what is -=?The `-=` operator is a shorthand way of writing a subtraction assignment in Python. It subtracts the value on the right from the variable on the left and then assigns the result back to that variable.

#so it is like saying i = i - 2?
#Exactly! The expression `i -= 2` is equivalent to `i = i -
#but then the last one -1 is like it doesn't met so it the condition and it stops the loop?
#Yes, that's correct! In the while loop you provided, the loop continues to execute as long as the condition `i > 0` is true. When `i` becomes -1 after the subtraction, the condition `i > 0` is no longer satisfied, so the loop
#but the results of the loops still exist and then the compter will print the last value of i which is -1?


#Ah, I see the confusion! Let's clarify what happens in your while loop:
#```python
#i = 5
#while i > 0:
#    i -= 2         
#    print(i)
#```

#1. Initially, `i` is 5.
#2. In the first iteration, `i` becomes 3 (5 - 2), and it prints 3.
#3. In the second iteration, `i` becomes 1 (3 - 2), and it prints 1.
#4. In the third iteration, `i` becomes -1 (1 - 2), and it prints -1.   
#5. Now, `i` is -1, which does not satisfy the condition `i > 0`, so the loop stops.
#So the output is indeed:   



#functions
#Functions are blocks of code that perform a specific task and can be reused throughout your program.   

#return statements
#A return statement is used in a function to send a value back to the caller. When a function is called, it can perform its task and then return a value to the part of the program that called it. This allows you to capture the result of the function and use it later in your code. If a function does not have a return statement, it will return `None` by default.  
#specify default values for parameters
#give me an example of a function with a return statement and default parameter values.
#Sure! Here's an example of a function that calculates the area of a rectangle. It has two parameters: `length` and `width`, with default values for both parameters. The function returns the calculated area.

#```python       
def calculate_rectangle_area(length=1, width=1):
    return length * width
## You can call this function with or without providing arguments. If you don't provide arguments, it will use the default values.
# Example calls:        
# 
# ```

def subtract_numbers(a=5, b=5):
    return a - b
print(subtract_numbers(10))  

#why output is 5? Because when you call `subtract_numbers(10)`, you are providing a value for the first parameter `a`, which is 10. The second parameter `b` uses its default value of 5. So the function calculates `10 - 5`, which equals 5, and that is what gets returned and printed.
#but and b are both 5 by default, so why is it not 0?
#The reason the output is not 0 is that when you call `subtract_numbers(10)`, you are explicitly providing a value for the first parameter `a`. This means that `a` is 10, not the default value of 5.  


#import modules
#In Python, a module is a file containing Python code (functions, classes, variables, etc.) that can be imported and used in other Python programs. Modules help organize code into manageable sections and promote code reusability. You can import a module using the `import` statement, and



#then you can access its functions, classes, and variables using the module's name.

#is it import? which command to import a module?
#Yes, the command to import a module in Python is `import`. You can use it to bring in a module and access its contents. Here's an example:


#import only the sqrt function from the math module
from math import sqrt

#import a module with an alias
import math as m

import datetime
#what does this mean import datetime?
#The statement `import datetime` is used to import the `datetime` module in Python. The `datetime` module provides classes for manipulating dates and times. By importing this module, you can access#
#get the current date using the datetime module?
current_date = datetime.date.today()