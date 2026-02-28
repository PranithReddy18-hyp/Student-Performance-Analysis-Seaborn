import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data={
    "absences":[0,2,5,10,3,8,12,1,4,6],
    "final_grade":[85,78,60,50,72,58,45,88,70,65]
}
df = pd.DataFrame(data)
sns.set_context("poster")
sns.regplot(data=df,x="absences",y="final_grade",scatter=True,color="skyblue")
sns.despine(left=False)
plt.title("Impact of absences on Studies")

plt.show()