def solution(A):
    # Sort the array in ascending order
    A.sort()

    # Check every group of three adjacent numbers
    for i in range(len(A) - 2):
        if A[i] + A[i + 1] > A[i + 2]:
            return 1

    # No valid triangle was found
    return 0