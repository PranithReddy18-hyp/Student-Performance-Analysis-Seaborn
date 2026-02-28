import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data={
    "gender":["MALE","FEMALE","FEMALE","MALE","MALE","FEMALE","MALE","FEMALE"],
    "final_grade":[70,75,80,65,60,85,55,90]
}
df=pd.DataFrame(data)
sns.set_style("ticks")
sns.set_context("poster")
sns.violinplot(data=df,x="gender",y="final_grade",hue="gender",palette="Set1")
sns.despine(left=False)

plt.title("Gender-Based Grade Analysis")
plt.show()