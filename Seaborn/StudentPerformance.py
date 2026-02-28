import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data={
    "study_line":[1,2,3,4,5,6,2,3,4,5],
    "final_grade":[40,50,55,65,70,80,48,60,68,75]

}
df = pd.DataFrame(data)
sns.set_context("poster")
sns.set_style("ticks")
sns.scatterplot(data=df,x="study_line",y="final_grade",hue="final_grade",palette="Set1")
sns.despine(left=False)
plt.title("Student Performance Analysis")
plt.show()