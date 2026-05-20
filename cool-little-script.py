def sensitive_information():
    info = input("Type your info to save, separate with comma, Gmail first, Password second, Username third: ").split(",")
    gmail = info[0].strip()
    password = info[1].strip()
    username = info[2].strip()
    return gmail, password, username

# TODO: add rng system, inventory, and the shop
