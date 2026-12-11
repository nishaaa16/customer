import pandas as pd

data = {'Study_hours': [2,4,5,6,3,7,4],'Attendence':[65,80,90,55,95,75,98,82],'Department':['IT','CSE','IT','ECE','CSE','ECE','IT','CSE'],'Marks':[55,72,88,45,92,68,96,78]}
df = pd.DataFrame(data)
print(df)