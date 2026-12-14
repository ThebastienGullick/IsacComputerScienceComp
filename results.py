#############
#results    #
#############
#results will be shown here
#and then a plan on how to lower emissions

#varibles for later
total=0
totalemissions=0
short=0
medium=0
long=0

journeys = []  #creates list for journeys
waystolower=0

#printing text file menu/guide
file1 = open("resultspage.txt")
print(file1.read())
file1.close()

# Read the file
with open("results.txt", "r") as file:
    for line in file:
        if line.strip():
            total=total+1
            journeys.append(float(line.strip()))

################################################the facts##############################################################################################################################
print(f"Today you went on {total} journeys:")
print("")
for i in range(len(journeys)):
    if journeys[i] <=2:
        short=short+1
    if journeys[i] <= 5:
        medium=medium+1
    if journeys[i] >= 6:
        long=long+1
    totalemissions=totalemissions+ journeys[i] #for total emissions
    print("Journey", i + 1, "emitted", journeys[i], "kg of CO2")
print("") 
print(f"Your total emissions were {totalemissions}kg of C02")
##this is pointless jsut makes it look better
file1 = open("overview.txt")
print(file1.read())
file1.close()
# the actual overview
if totalemissions <= 2:
    result="Woah your emissions are extremly low"
    dontworry="This is super low well done, now the goal is to become carbon nutral so"
elif totalemissions <= 15:
    result="Your emission isnt to bad but they can also be improved alot!"
    dontworry="Hey your not to high so it should be easy to lower."
else:
    dontworry="Dont worry though"
    result="Your emissions are significantly high! You should try to find a way to cut it down"
    
if short != 0:
    shmessage=True
    waystolower=waystolower=waystolower+short
if medium != 0:
    medmessage=True
    waystolower=waystolower=waystolower+medium
waystolower=waystolower+long
print(result)
print()
but="You"
################################################# annayasis#########################################################################################
print(f"{dontworry} We also found {waystolower} ways to potentially decrease for c02 emissions")
print()
if short != 0:
    print(f"You took {short} journeys that would take less than 25 minites to walk!")
    print()
if medium != 0:
    print(f"You took {medium} walks that would take les than 25 minites to cycle")
    print()
if medium == 0 and short ==0:
    print("good job you took no drives that are considered short or medium! and could of been easily walked instead")
    but="but you still"
    print()
if long != 0:
    print(f" {but } took {long} long high c02 emitting jounreys. if you can try considering public transport(if your not already)! A veichale that releases less c02 or combining them into one trip")

    
