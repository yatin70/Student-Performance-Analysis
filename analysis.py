import pandas as pd
import matplotlib.pyplot as mat
df=pd.read_csv("result.csv")
print("Average Marks:");
print(df.mean(numeric_only=True))
print("\nHighest Marks:");
print(df.max(numeric_only=True))
print("\nLowest Marks:");
print(df.min(numeric_only=True))

grouped=df.groupby("Gender").mean(numeric_only=True)
print(grouped)

df[["Math","Physics","Chemistry","English","CS"]].mean().plot(kind="line")
mat.title("Average Marks by Subject")
mat.xlabel("Subjects")
mat.ylabel("Marks")
mat.show()
