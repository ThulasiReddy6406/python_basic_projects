file = open("file.txt","w") 
file.write("MY NAME IS G.THULASI NADHA REDDY\nMY FATHER IS G.LAKSHMI KANTHA REDDY")
file.close()
    
# file = open("file.txt","r")
# lines = file.readlines()
# file.close()

file = open("file.txt","a")
write = file.write("I LOVE MY FAMILY")
file.close()

file = open("file.txt","r")
lines = file.readlines()
print(lines)
file.close()

