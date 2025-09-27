#write in the file using with() function

with open('file.txt', 'w') as file:
    file.write('Writting the file using with function')
    file.close()


# split file into words
with open('file.txt', 'r') as file:
    data = file.readlines()
    for line in data:
        word = line.split()
        print(word)
file.close()