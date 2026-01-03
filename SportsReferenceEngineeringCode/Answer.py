import pandas as pd
import json

teamName = ['Tm']

with open(r'SportsReferenceEngineeringCode\Teams.json', 'r') as file: #Open and read the json file
    data = json.load(file) #Deserialize the json document into a python object

for team in data:
    teamName.append(team)

df = pd.DataFrame(columns=teamName) #creates df to have all columns be team names and 'Tm'
df['Tm'] = teamName[1:] + ['Tm'] #this sets all rows in the 'Tm' column to have the provided team names, plus 'Tm' at the bottom for the last row
df = df.set_index('Tm') #sets up pd to be indexed by team names
dfLen = len(teamName[1:])

for column in df: #iterate through all columns
    i = 0 #index variable
    while (i < dfLen): 
        temp = data[column].get(df.index[i])#this gets the W/L value from the JSON of the team in the column against the team in the row
        if(temp != None):#temp is none when it is comparing the team to itself
            df.at[df.index[i], column] = temp.get('L') #Since this is iterated row wise, the column team's L is the row team's W
        else:
            df.at[df.index[i], column] = 0 #cannot play yourself
        i+=1
    df.at[df.index[i], column] = column #This adds each column value to the bottom so team names appear at the top and bottom of the matrix


print(df)