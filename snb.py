
import seaborn as snb
import matplotlib.pyplot as plt
import pandas as pd

# fig, ax= plt.subplots(2,2)
# ax[0,0].plot([1,2,3], [10,20,30])
# ax[0,1].pie([10,30,50,60])
# ax[1,0].bar([1,2,3,4], [10,55,65,75])
# ax[1,1].hist([1,1,1,4,5,6,8])
# plt.show()
# data = snb.load_dataset("flights")
# print(data.head(10))
# data = {
#     "X":[1,2,3,4,5,2],
#     "Y":[10,25,30,30,50,45],
#     "Name":["A","B","C","D","E","F"]
# }

# df = pd.DataFrame(data)

# snb.barplot(x="month",y="passengers", data=data, errorbar=None)
# for i in data:
#     a = i.get_height()
#     plt.text(data["month"][0], a+1,a)
# snb.heatmap(df.corr(),annot=True)
# plt.show()

# snb.scatterplot(data=data, x="X", y="Y", hue= "Name")
# plt.show()

# snb.lineplot(data=data,x="Name",y="Y")
# plt.show()

# snb.kdeplot(data)
# plt.show()

# tips2= snb.load_dataset("tips")
# print(tips2.tail(5))
# corr= tips2.corr(numeric_only= True)
# snb.heatmap(corr,annot=True)
# plt.show()
# snb.clustermap(tips2.corr(numeric_only= True), annot= True)
# plt.show()

# snb.regplot(x= "total_bill", y= "tip", data= tips2)
# plt.show()

# snb.countplot(x="sex",  data= tips2)
# plt.show()

# snb.jointplot(x= "total_bill", y= "tip", data=tips2)
# plt.show()


