import random
def ballexperiment():
    ball=["Red",'Blue','Green']
    pick=random.choice(ball)
    color=ball.count("Red")/len(ball)
    print("prob of picking red ball is",color)
    if pick=='Red':
        print("red ball")
    else:
        print(pick,"ball")

ballexperiment()
