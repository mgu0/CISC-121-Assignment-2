def solution(a):
    # distinct counter variable
    distinct = 0

    # sort the list ascending
    a.sort()

    for i in range(len(a)):
        # check to see if distinct is at 0 or if the previous number is not the same as the current one
        if distinct == 0 or a[i-1] != a[i]:
            # increment the distinct counter by 1 if its not
            distinct += 1

    # return number of distinct numbers
    return distinct