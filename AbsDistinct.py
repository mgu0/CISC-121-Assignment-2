def solution(a):
    # counter variable
    distinct = 0

    # for loop to convert all the numbers in the list to their absolute values
    for i in range(len(a)):
        a[i] = abs(a[i])

    # sort the list in ascending order
    a.sort()

    # loops through every index in the list
    for i in range(len(a)):
        # check to see if distinct is at 0 or if the previous number is not the same as the current one
        if distinct == 0 or a[i-1] != a[i]:
            # increment the distinct counter by 1 if its not
            distinct += 1

    # return number of distinct numbers
    return distinct