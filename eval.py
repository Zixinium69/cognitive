import pandas as pd

data = {"Name" : ["Amit", "Neha", "Raj", "Priya", "Karan"],
        "Branch" :["CSE","IT","CSE","IT","CSE"],
        "Marks" :[78,92,65,85,92]}

#q1
df = pd.DataFrame(data)
print(df.shape)
print(df.describe())

#q2
marks = df["Marks"].tolist()
marks.sort()
print(marks[-3:])

#q3
stud = {"Amit" :78, "Neha" :92, "Raj" :65, "Priya" :85, "Karan" :92}
result = {name : marks for name, marks in stud.items() if marks > 75}
print(result)

#q4
res = df[(df["Branch"] == "CSE") & (df["Marks"] > 70)]
print(res)

#q5
high = df["Marks"].max()
res1 = df[df["Marks"] == high]
print(res1[["Name", "Marks"]])

