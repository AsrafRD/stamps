def is_prime(number):
    if number < 2:
        return False
    
    for i in range (2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True

result = []

for number in range(1, 100):
    if is_prime(number):
        continue

    if number % 15 == 0:
        result.append("FooBar")
    elif number % 3 == 0:
        result.append("Foo")
    elif number % 5 == 0:
        result.append("Bar")
    else:
        result.append(str(number))

print(" ".join(result))