def new_data(user_input, filename = "new_data.txt"):
    with open(filename, "r") as f:
        lines = f.read().splitlines()

    if user_input not in lines:
        with open(filename, "a") as f:
            f.write(user_input + "\n")