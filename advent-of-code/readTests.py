def get_test_list(file_name):
    test_list = []
    skip_characters = " #\n"
    with open(file_name, "r") as file:
        for line in file:
            if line[0] in skip_characters:
                continue
            else:
                test_list.append(line.rstrip())
    return test_list
