# Homework 3: Z-Score Python Script (Group Homework)

#################
#  SAMPLE DATA  #
#################
# First data set: a list of positive integers (not a normal distribution)
population1 = [14, 28, 96, 97, 21, 29, 29, 4, 58,
               42, 25, 97, 49, 33, 75, 53, 14, 53,
               45, 87, 75, 66, 62, 55, 57, 44, 44,
               94, 19, 96, 12, 59, 86, 88, 61, 68,
               37, 64, 19, 46, 68, 98, 19, 54, 65,
               30, 1, 82, 76, 3]

# Second data set: a list of negative and positive integers (normal distribution)
population2 = [-16, 10, -15, -6, -5, -20, -11, 9, -9,
               -7, 5, -14, 6, -10, -22, -19, 21, 11,
               -18, -13, -24, -21, 14, 19, 20, 13, 16,
               8, 4, 3, 18, 22, 17, 7, -12, -3,
               23, -8, 2, -2, -4, 1, 12, -25, -1,
               15, 0, -23, -17, 24]

# Third data set: a list of positive integers (normal distribution)
population3 = [125, 475, 275, 550, 350, 325, 575,
               25, 225, 150, 425, 75, 175, 650,
               600, 625, 675, 250, 100, 0, 375,
               500, 400, 450, 300, 525, 50, 200]


#################
#  FUNCTIONS    #
#################

def mean(data_set):
    """
    This function will return the mean of the data_set(population)
    **Do not change this function**
    """
    return sum(data_set) / len(data_set)


def stdev(data_set, avg):
    """
    This function will return the standard deviation of the data_set(population), given the mean of the data_set (avg)
    **Do not change this function**
    """
    variance = sum([(integer - avg) ** 2 for integer in data_set]) / len(data_set)
    # return the square root of the variance calculation
    return variance ** .5


def least(data_set):
    """
    Returns the least value in the data_set(population)
    **Do not change this function**
    """
    return min(data_set)


def greatest(data_set):
    """
    Returns the greatest value in the data_set(population)
    **Do not change this function**
    """
    return max(data_set)


# Your grader will use this function to help them verify your code
def test_z_score_function():
    pop1_avg = mean(population1)
    pop1_sd = stdev(population1, pop1_avg)

    mean_z_score_p1 = z_score(pop1_avg, pop1_avg, pop1_sd)

    pop2_greatest = greatest(population2)
    pop2_avg = mean(population2)
    pop2_sd = stdev(population2, pop2_avg)

    greatest_z_score_p2 = z_score(pop2_greatest, pop2_avg, pop2_sd)

    print("The z-score of the mean of population1 is", mean_z_score_p1)
    print("The z-score of the greatest value of population2 is", greatest_z_score_p2)


#######################################################
# YOUR CODE GOES BELOW THIS BOX.                      #
#                                                     #
# Complete the following z_score function.            #
# You may call the functions above,		              #
#   but do not define any others (except for testing) #
# You may use arithmetic operators                    #
#  (i.e., +, -, *, **, /) but not Python Boolean      #
#  (call the provided functions instead)              #
#                                                     #
# Be sure to include names of the group members that  #
# participated in the group assignment work           #
#######################################################

def z_score(x, mu, sigma):
    """
    x is the population item
    mu is the population mean
    sigma is the population standard deviation

    Returns the z-score of x
    """

    # Participating group member names: Douglas Kearns, Stephen Lingo, and Davin Doggett

    # Your code goes between this comment and the return statement
    return (x - mu) / sigma
# AUTOMATED TEST
def run_group_tests():
    print("--- Starting Automated Tests for Group 27 ---")

    # List of test cases: (X, Mu, Sigma, Expected Z-Score)
    test_cases = [
        (4, 10, 6, -1.0),
        (6, 6, 15, 0.0),
        (1052, 89, 650, 1.481538462),
        (125, 85, 250, 0.16),
        (5000, 3500, 1000, 1.5),
        (-162, -36, -25, 5.04),
        (27, 5, 95, 0.2315789474),
        (89, 23, 120, 0.55),
        (8, 24, 5, -3.2),
        (50, 36, 96, 0.1458333333)
    ]

    all_passed = True

    for i, (x, mu, sigma, expected) in enumerate(test_cases):
        # Call the group's z_score function
        actual = z_score(x, mu, sigma)

        # Rounded to 7 decimal places to handle minor floating-point math differences
        if round(actual, 7) == round(expected, 7):
            print(f"Test {i + 1} Passed! Expected: {expected} | Actual: {actual}")
        else:
            print(f"Test {i + 1} FAILED. Expected: {expected} | Actual: {actual}")
            all_passed = False

    print("---------------------------------------------")
    if all_passed:
        print("SUCCESS: All Group test cases passed!")
    else:
        print("WARNING: Some tests failed. Check the algorithm.")

# Run the tests
run_group_tests()



print(z_score(4, 10, 6))
