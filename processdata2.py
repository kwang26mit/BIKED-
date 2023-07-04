# 2/21/23

# To parse the data, keep in mind the format of the Qualtrics survey.
# First row contains labels such as "Progress", "Duration", etc.
# First row also contains questions in the format "(IMAGE NUM)_(QUESTION NAME)_(METRIC)", where 
# metrics 1, 2, 3 are uniquness, stylishness, and usefulness respectively.
# Starting from the fourth row holds responses.

# The order of the columns are as follows (starting from column 0).
# 4: "Progress"
# 5: "Duration (in seconds)"
# 6: "Finished"
# 7: "Responseid"

# The index of the Random_id as well as the index of attention and screen questions are dependent 
# on the number of questions. Q3 is the screen question and Q6 is the attention question.

import csv

NAME_OF_FILE = "test 2.csv"
NUM_OF_IMAGES = 5
SCREEN_ANSWER = "3"
ATTENTION_ANSWER = "Yes"
TEST_INDICES = {"Progress": 4, "Duration (in seconds)": 5, "Finished": 6, "Responseid": 7, "FirstQuestion": 17, "Screen": 32, "Attention": 48, "random id": 64}

# Save the data into three different NUM_OF_RESPONSES by NUM_OF_IMAGES matrices, each for uniqueness, stylishness, and usefulness.

def setup_data():
    with open(NAME_OF_FILE, newline = "") as csvfile:
        rows = csv.reader(csvfile, delimiter = ",")
        data = [row for row in rows]
        NUM_OF_RESPONSES = len(data) - 3

        unique = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        stylish = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        useful = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        valid = [unique, stylish, useful]

        unique_all = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        stylish_all = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        useful_all = [[0] * NUM_OF_IMAGES for i in range(NUM_OF_RESPONSES)]
        all = [unique_all, stylish_all, useful_all]

        invalid_rows = []
        for i in range(3, NUM_OF_RESPONSES + 3):
            response = data[i]
            # invalid
            if not (response[TEST_INDICES["Screen"]] == SCREEN_ANSWER and response[TEST_INDICES["Attention"]] == ATTENTION_ANSWER):
                invalid_rows.append(i)
            for j in range(TEST_INDICES["FirstQuestion"], TEST_INDICES["random id"]):
                if j == TEST_INDICES["Screen"] or j == TEST_INDICES["Attention"]:
                    continue
                question = data[0][j]
                answer = data[i][j]
                if answer:
                    question = question.split("_")
                    image = int(question[0])
                    metric = int(question[2])
                    all[metric - 1][i - 3][image - 1] = int(data[i][j])
                    valid[metric - 1][i - 3][image - 1] = int(data[i][j])

        # delete invalid rows from valid arrays
        invalid_rows.reverse()
        for row in invalid_rows:
            for i in range(3):
                valid[i].pop(row)
        
        return all, valid

def average(data, image):
    # data is 2d array with responses as rows and images as cols
    total = 0
    responses = 0
    for i in range(len(data)):
        answer = data[i][image - 1]
        if answer:
            total += answer 
            responses += 1
    return total/responses

def stdev_mean(data, image):
    # data is 2d array with responses as rows and images as cols
    # stddev_mean = mean/sqrt(num_of_samples)
    mean = average(data, image)
    for i in range(len(data)):
        answer = data[i][image - 1]
        if answer:
            total += answer
    return mean/(total**0.5)

all, valid = setup_data()