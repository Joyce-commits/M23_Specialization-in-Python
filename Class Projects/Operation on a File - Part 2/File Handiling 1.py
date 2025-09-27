with open("Codingal.txt", "w") as file:
    file.write("Welcome to Codingal")
file.close()

# Split file into words
with open("Codingal.txt", "r") as file:
    data = file.readlines()
    print("Words in this file are.....")
    for line in data:
        word = line.split()
        print(word)
file.close()
