fp = open("text.txt") #open fro resad is by default
print(fp.read()) #read the content of the file
fp.close() # we close the file ( not really needed here)

# this can also be done like this
print("or in another way:")
with open("text.txt") as fp:
    print(fp.read())
    #the file is open in nthis context
#now im no  longer in the context
#read line by line and can also process it
with open("text.txt") as fp:
    for line in fp: #use for to read line by line
        # print(line.capitalize(), end="")
        print(line.capitalize())
        # "bob".capitalize().replace("o","i").center(100)
