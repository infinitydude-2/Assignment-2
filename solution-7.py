def solution(A):
    # Sort the array
    A.sort()

    n = len(A)

    # Product of the three largest numbers
    product1 = A[n - 1] * A[n - 2] * A[n - 3]

    # Product of the two smallest numbers
    # and the largest number
    product2 = A[0] * A[1] * A[n - 1]

    # Return the larger product
    if product1 > product2:
        return product1
    else:
        return product2