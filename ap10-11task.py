# 1.Can blocks exist without the others?
# except
# Usually, you need at least one except if you’re not using finally alone. According to sources, if you are using else, you must have an except too.
# But: you can have a try … finally without any except. 

# else
# else is optional.
# You cannot use else without an except — Python requires at least one except if you write else. 
# The else block is executed only if no exception was raised in the try block. 

# finally
# finally is also optional. 
# But when finally is present, it always runs, whether or not an exception occurred. 
# You can pair finally with except, or use it on its own with try (i.e., try … finally is valid). 

# 2: try nested try and except blocks

# try:
#     # Outer try
#     x = int(input("Enter numerator: "))
#     y = int(input("Enter denominator: "))
#     result = x / y

#     try:
#         # Inner try
#         print("Result is", result)
#         z = [1, 2, 3]
#         print(z[5])  # This will cause IndexError
#     except IndexError:
#         print("Caught inner IndexError: list index out of range")
#     finally:
#         print("Inner finally!")  # always runs for the inner try

# except ZeroDivisionError:
#     print("Caught outer ZeroDivisionError: division by zero")
# except ValueError:
#     print("Caught outer ValueError: invalid integer")

# finally:
#     print("Outer finally!")
