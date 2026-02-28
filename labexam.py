#1
import pandas as pd        
import numpy as np            
tracker=pd.read_csv({'day':[1,2,3,4,5,6,7,8,9,10],
                    'steps':[1079,5608,7059,6879,6845,7865,1890,2859,2815,3089]})
print("i)10*2 Array('day','steps'):\n",tracker)
#2
tracker['updated_steps']=tracker['steps']+1000
print(tracker[['day','updated_steps']])
#3
above_7000=tracker[tracker['updated_steps']>7000]
print("nii)(steps walked more than 7000:\n",tracker[['day','updated_steps']])
#4
sorted_steps=np.sort[['day','updated_steps']]
print("niv)(steps walked in sorted order:\n",sorted_steps)
    