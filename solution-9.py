def solution(A):
    # Create two pointers
    left = 0
    right = len(A) - 1

    count = 0
    previous = None

    while left <= right:

        # Find the larger absolute value
        if abs(A[left]) >= abs(A[right]):
            value = abs(A[left])
            left += 1
        else:
            value = abs(A[right])
            right -= 1

        # Only count a value if it is different
        # from the previous absolute value
        if value != previous:
            count += 1
            previous = value

    return count