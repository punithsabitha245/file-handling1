# open the file in read mode
file_read = open('File handling.txt', 'r')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

# open the file in write mode
file_write = open('File handling.txt', 'w')
# write in the file
file_write.write(" File in write mode ....")
file_write.write("Hi! I am Penguin. I am 1 yr. old ")
file_write.close()

# open the file in append mode
file_append = open('File handling', 'a')
# append the file
file_append.write(" File in append mode ....")
file_append.write("Hi! Iam penguin. iam 1 yrs old ")
file_append.close()
