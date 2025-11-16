number = 100
div = 1

try:
    result = number / div
except ZeroDivisionError:
    print('Divided by zero...')
except ValueError:
    print('Not a value...')
else:
    print(result)
finally:
    print('Done')