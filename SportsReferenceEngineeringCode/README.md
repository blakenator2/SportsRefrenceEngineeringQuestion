Since the 'TM' was not included in the JSON file, I added it for continuity.

Lines 6-7 open up the JSON file and read it into a python object.

Using that json object, I can extract every team and add it to a list of strings,
since that for loop will only look at every JSON object, not whats inside of them.

Then, I create a pandas dataframe as it is the easiest way I know to create a matrix
I create this dataframe with the entire list as the column names.
I then added all of the team names to the 'Tm' column, this allows me to use .set_index to 
make the team names the index of the matrix.
I also added 'Tm' to the bottom of this column, this will allow me to add the team names at the bottom,
like in the example.

I then initialized the length of the dataframe so the program only has to calculate the value once.

I then iterate through all of the columns with an index variable which allows me to iterate through the 
rows at the same time. i=0 in the loop since I want it to reset after the nested loop reaches the end of the matrix.

I check that the index is still in bounds, then I get the Win Loss value of the row team compared to the 
column team.

If that value is equal to 'None' that means that specific row is comparing the same teams. That is why the else 
clause sets that value equal to 0.
If it isn't, I want to grab the Loss value of that previous value since it is iterated row wise, 
the column team's L is the row team's W.

The index incriments.

Finally, I add the team name of that column to the bottom, making the matrix easier to read.

Then, I print out the dataframe.