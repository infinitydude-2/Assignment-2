def solution(A):
    # Sort the array
    A.sort()

    # Create two pointers
    left = 0
    right = len(A) - 1

    smallest = abs(A[left] + A[right])

    while left <= right:
        total = A[left] + A[right]

        # Update the smallest absolute sum
        if abs(total) < smallest:
            smallest = abs(total)

        # Zero is the smallest possible result
        if total == 0:
            return 0

        # Increase the sum if it is negative
        elif total < 0:
            left += 1

        # Decrease the sum if it is positive
        else:
            right -= 1

    return smallest