import numpy as np
import math
import random
import matplotlib.pyplot as plt

coords=np.linspace(0,100,10)
#gives me 10 equidistnat numbers in 0,100

#a list for the coordinates of DOMs:
doms1=[]

for i in range (10):
    for j in range (10):
        for k in range (10):
            doms1.append([coords[i],coords[j],coords[k]])
doms=np.array(doms1)

#making a random direction vector for the neutrino:

rx= random.uniform(-1,1)
ry=random.uniform(-1,1)
rz=random.uniform(-1,1)
length=math.sqrt(rx**2+ry**2+rz**2)
vec_u=[rx/length, ry/length, rz/length]
print("direction of neutrino:", vec_u)

speed=random.uniform(1,3)

#choosing a random collision point:

col=np.array([random.uniform(10,25), random.uniform(10,25), random.uniform(10,25)])
start_col=col.copy() #saving this starting point

#since we know that cherenkov angle is usually 40.2 degrees, we can check which DOMs get triggered, using sin(40.2):
    
#for finding the perpendicular magnitude, we resolve the displacement vector hyp:

time=[]
t=0
dt=0.5
triggered=[]
final_doms={}
while len(time)!=100:

    hyp=doms-col #makes an array of all the displacement vcetors from the position of the DOM to the point of collision
    hyp_length=[]             
    for i in hyp:
        length1=math.sqrt(i[0]**2+i[1]**2+i[2]**2)
        hyp_length.append(length1)
    
    dots=[]
    for i in hyp:
        d=i[0]*vec_u[0]+i[1]*vec_u[1]+i[2]*vec_u[2]
        dots.append(d)

    dot=np.array(dots) #parallel component

    hyp_length=np.array(hyp_length)

    perp=np.sqrt(hyp_length**2-dot**2) #perpendicualr length

    sin=perp/hyp_length #array of all possible sin theetas

    ch_angle=math.sin(math.radians(40.2))

    
    for i in range(len(sin)):
        if i not in triggered and dot[i]>=0 and abs(sin[i]-ch_angle)<0.08: #the number of doms being activated (lying on the cone)
            triggered.append(i)
            if t not in final_doms:
                final_doms[t] = []
            final_doms[t].append(doms[i].tolist())
            
    time.append(t)
    t+=0.5
    col=col+speed*np.array(vec_u)*dt
print(final_doms)

ax=plt.axes(projection="3d")

ax.scatter(doms[:, 0], doms[:, 1], doms[:, 2], color="gray", alpha=0.1)


for t,dom_list in final_doms.items():
    if t<=10:
        for coord in dom_list:
            ax.scatter(coord[0],coord[1],coord[2],color="red")
    elif t<=20:
        for coord in dom_list:
            ax.scatter(coord[0],coord[1],coord[2], color="orange")
    elif t<=30:
        for coord in dom_list:
            ax.scatter(coord[0],coord[1],coord[2], color="green")
    else:
        for coord in dom_list:
            ax.scatter(coord[0],coord[1],coord[2], color="blue")
ax.plot([start_col[0],col[0]],[start_col[1],col[1]], [start_col[2],col[2]], color="black", linewidth=2)
            

plt.grid(True)
plt.show()

    
    





        
    





             
     
     
            
