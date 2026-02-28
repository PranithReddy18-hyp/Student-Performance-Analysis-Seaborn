import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "parent_education":["High","Low","Medium","High","Low","Medium","High","Low"],
    "final_grade":[85,60,70,88,55,72,90,58]
}
df = pd.DataFrame(data)
sns.set_context("poster")
sns.boxplot(data=df,x="parent_education",y="final_grade",hue="parent_education",palette="Set2")
sns.despine(left=False)
plt.title("Parent Education Influence")
plt.show()