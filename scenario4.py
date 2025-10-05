def perform_operation(numbers):
    total = 0
    product = 1

    for num in numbers:
        total = total + num
        product = product * num

    average = total/len(numbers) if numbers else 0

    return total, product, average
