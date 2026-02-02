import turtle
import random
import matplotlib.pyplot as mpl
import statistics




# get user to choose number of steps and trials
numsteps = int(input("Choose number of steps: "))
numtrials = int(input("Choose number of trials: "))

avg1 = 0
std1 = []

def steppingstones(): # each individual walk
    xvalues = [] 
    currentx = 0
    yvalues = []
    global avg1
    global std1
    for j in range(numsteps):
        
        bool1 = random.randint(0,1)
        if bool1 == 0: 
            currentx -= 1
            xvalues += [currentx]
        if bool1 == 1:
            currentx += 1
            xvalues += [currentx]
        yvalues += [j+1]
        
    mpl.plot(yvalues,xvalues)
    avg1 += running_avg(xvalues)
    std1 += xvalues
    return xvalues

def running_avg(list_of_things):
    return (sum(list_of_things) / len(list_of_things))






for j in range(numtrials): # repeating for the number of trials we want to do
    steppingstones() 
    

avg1 /= numtrials
final_std = statistics.stdev(std1)
print(f'Average = {avg1}')
print(f'Standard Deviation = {final_std}')
mpl.show()






