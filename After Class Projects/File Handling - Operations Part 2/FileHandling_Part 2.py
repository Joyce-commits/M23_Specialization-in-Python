# create a new file

file = open('new_file.txt', 'x')
file.close()


#Check if the file exist
import os
if os.path.exists('file.txt'):
    os.remove('new_file.txt')
else:
    print('file not exist')

