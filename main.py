vowels = "aeoiu"

while True:
    string = input("enter a word (or exit for type stop)  ")
    if string.lower() == "stop":
        break
    count = 0
    for i in string.lower():
        if i in vowels:
            count += 1

    print(count)