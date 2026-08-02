#exceptions and errors
assert 1 == 1, "This will not raise an exception"
assert 1 == 2, "This will raise an exception"

#optional error message to assertion?

#handle exceptions using try and except
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")          
else:
    print("Division successful")        
finally:
    print("Execution completed")

    #what does finally block do? It will always execute, regardless of whether an exception was raised or not. It is typically used for cleanup actions, such as closing files or releasing resources.  
    #what is the main reason to create user-defined exceptions? The main reason to create user-defined exceptions is to provide more specific and meaningful error messages for your application. By creating custom exception classes, you can handle specific error conditions in a way that is more relevant to your application's logic and requirements. This can make your code easier to read, maintain, and debug, as well as improve the overall user experience by providing clearer feedback when errors occur.  
    #triggering an exception using raise statement? You can trigger an exception in Python using the raise statement. The raise statement allows you to create and throw exceptions intentionally, either by raising built-in exceptions or by raising custom exceptions that you define. This is useful for signaling error conditions or exceptional situations in your code. 
    class MyException(Exception):
        pass
    