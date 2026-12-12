#############
#Home screen#
#############
#this will be the first page you see with #an overview of the project and how to get #to each part

#varibles for later
x=False
invalid="Enter next action:"
#printing text file menu/guide
file1 = open("menu.txt")
print(file1.read())
file1.close()
#make sure we get a valid input
while x == False:
    try:
         nextaction=int(input(invalid))   
         if nextaction == 1 or nextaction ==2:
             x= True
         else: 
             x = False
             strnextaction=str(nextaction)
             invalid="Enter 1 or 2 depending on what you want to do(" + strnextaction +" is not an option)"
             
    except ValueError:
        x= False
        invalid="(Enter next action(1 or 2 , those are the only inputs )"
        invalid = invalid 
