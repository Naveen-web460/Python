def fibonacci_series(n):
    if n <= 0:
        return 'Invalid input'
    elif n == 1:
        print(0)
    else:
        a, b = 0, 1
        print(a, b, end=' ')
        for _ in range(n - 2):
            c = a + b
            print(c, end=' ')
            a, b = b, c

n = int(input("Enter n value: "))
result = fibonacci_series(n)
if result == 'Invalid input':
    print(result)
