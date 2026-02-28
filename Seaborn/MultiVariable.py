import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data={
    "study_time(Hours)":[1,2,3,4,5,6,2,3,4,5],
    "absences(Days)":[5,4,3,2,1,0,6,5,2,1],
    "final_grade":[50,55,60,65,70,80,48,58,68,75]
}
df = pd.DataFrame(data)
sns.set_style("ticks")
sns.set_context("talk")
columns = ["study_time(Hours)","absences(Days)","final_grade"]
sns.set_context("notebook")
sns.pairplot(data=df[columns],palette="Set2",diag_kind="kde",hue="study_time(Hours)")
plt.show()