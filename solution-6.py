def solution(A):
    # Check if the array is empty
    if len(A) == 0:
        return 0

    # Sort the array
    A.sort()

    count = 1

    # Count each new distinct value
    for i in range(1, len(A)):
        if A[i] != A[i - 1]:
            count += 1

    return count