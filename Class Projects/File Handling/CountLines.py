file = open('sample1.txt', 'r')

content = file.read()

list = content.split('\n')

counter = 0

for i in list:
    if i:
        counter = counter+1

print("Number of lines in the file:", counter)
file.close()
