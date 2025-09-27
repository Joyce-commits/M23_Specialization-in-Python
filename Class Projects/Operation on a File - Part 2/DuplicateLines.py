# Program to eliminate repeated lines from  a file

# Creating the output file

outputfile = open('Updatedfile.txt', 'w')

# reading the input file
inputfile = open('Repeated.txt', 'r')

# Holds lines already seen
lines_seen_so_far = set()
print("Eliminating duplicate lines...")

# Iterating each line in the  file
for line in inputfile:
    if line not in lines_seen_so_far:
        outputfile.write(line)
        lines_seen_so_far.add(line)

# Closing the file
inputfile.close()
outputfile.close()
