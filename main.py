import pandas as pd
import numpy as np

#First level min
def firstMin(dist, i):
    global n_cities
    min1 = float('inf')
    for k in range(n_cities):
        if dist[i,k] < min1 and i != k:
            min1 = dist[i,k]
 
    return min1

#Second level min
def secondMin(dist, i):
    global n_cities
    first, second = float('inf'), float('inf')
    for j in range(n_cities):
        if i == j:
            continue
        if dist[i,j] <= first:
            second = first
            first = dist[i,j]
 
        elif(dist[i,j] <= second and
             dist[i,j] != first):
            second = dist[i,j]
 
    return second

#a=open('rnoneuc_100','r')
pr_type=input('')
n_cities=int(input(''))
curr_path=[0]
level=1
dy_dict={}
curr_weight=0
lower_bound=0
coor=[]
dist=[]

for i in range(n_cities):
    a1=input('')
    a1=a1.replace('\n','')
    b=list(a1.split(' '))
    coor.append(b)
for j in range(n_cities):
    a1=input('')
    a1=a1.replace('\n','')
    b=list(a1.split(' '))
    dist.append(b)
#print(coor)
#print(dist)
coor=np.array(coor)
coor=coor.astype(float)
dist=np.array(dist)
dist=dist.astype(float)

## Greedy Algorithmn

path_gr=[0]
while len(path_gr)<n_cities:
    a=list(dist[path_gr[-1]])
    ad=True
    while ad:
        b=float('inf')
        c=0
        for i in range(len(a)):
            if a[i]!=0 and a[i]<b:
                b=a[i]
                c=i
        if c not in path_gr:
            path_gr.append(c)
            ad=False
        else:
            #print(a)
            #print(path_gr)
            #print(c)
            a[c]=0

#print(path_gr)

def path_length_finder(i1,dist):
    dis=0
    for i in range(len(i1)):
        
        if i==len(i1)-1:
            di=dist[i1[i],0]
            #print(di)
        else:
            di=dist[i1[i],i1[i+1]]
            #print(di)
        dis=dis+di
    return dis

#Branch and Bound
lower_bound=path_length_finder(path_gr,dist)
curr_bound=lower_bound
curr_bound_dict={}

for i in range(n_cities):
        curr_bound += (firstMin(dist, i) +
                       secondMin(dist, i))
curr_bound = curr_bound / 2
#print(curr_bound)
# if curr_bound>lower_bound:
#     curr_bound=lower_bound



dy_dict={}
dy_dict[1]=[i for i in range(1,n_cities)]
#print(dy_dict)

def add_extra_level(dy_dict,level):
    global n_cities
    if level not in dy_dict.keys():
        temp=[]
        for i in dy_dict.keys():
            temp.append(dy_dict[i][0])
        dy_dict[level]=[]
        for j in range(1,n_cities):
            if j not in temp:
                dy_dict[level].append(j)
    return dy_dict
   
def current_weight(l,dist):
    dis=0
    for i in range(len(l)):
        
        if i==len(l)-1:
            return dis
            #print(di)
        else:
            di=dist[l[i],l[i+1]]
            #print(di)
        dis=dis+di
    #return dis

while len(curr_path)<n_cities:
    if len(dy_dict[1])==0:
        break
    #print(len(curr_path))
    # if level==1:
    #     curr_bound=lower_bound
    temp1=curr_bound
    if len(dy_dict[list(dy_dict.keys())[-1]])>0:
        if dy_dict[list(dy_dict.keys())[-1]][0] not in curr_path:
            curr_path.append(dy_dict[list(dy_dict.keys())[-1]][0])
            curr_weight=current_weight(curr_path,dist)
        
        if level == 1:
            curr_bound -= ((firstMin(dist, curr_path[level - 1]) +
                                firstMin(dist, i)) / 2)
        else:
            curr_bound -= ((secondMin(dist, curr_path[level - 1]) +
                                 firstMin(dist, i)) / 2)
                
        #dec=input('Next level?')
        if curr_weight+curr_bound<lower_bound:
            level=level+1
            curr_bound_dict[level]=curr_bound
            dy_dict=add_extra_level(dy_dict,level)
        else:
            dy_dict[list(dy_dict.keys())[-1]]=dy_dict[list(dy_dict.keys())[-1]][1:] #Horizontal shifting
            curr_path=curr_path[:-1]
            curr_weight=current_weight(curr_path,dist)
            curr_bound=temp1
        
    else:
        del dy_dict[list(dy_dict.keys())[-1]] #Vertical shifting
        del curr_bound_dict[level]
        curr_path=curr_path[:-1]
        level=level-1
        dy_dict[level]=dy_dict[level][1:]
        curr_bound=curr_bound_dict[level]

final_path=[]
if len(curr_path)==n_cities:
    if path_length_finder(curr_path)>path_length_finder(path_gr):
        final_path=curr_path
    else:
        final_path=path_gr
else:
    final_path=path_gr

final_path_str=''
for i in final_path:
    final_path_str=final_path_str+' '+str(i)
print(final_path_str)
