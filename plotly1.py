# linelot, barplot, scatterplot, histogram, box plot, pie , heatmap, time series, buuble chart, treemap & sunburnst,
#  dashbasis, maps, animations

import plotly.express as px
import pandas as pd
# data = {
#     "months": ["january", "feb", "mar", "apr", "may", "june"],
#     "collection": [1000,500,500,290,800,60],
#     "loss": [100,100,2000,40,50,60],
#     "date": ["2026-06-29", "2026-02-26", "2026-05-19", "2026-09-17", "2026-01-01", "2026-09-09"]
# }
# df= pd.DataFrame(data)
# lineplt = px.line(df, x= "months", y = ["collection", "loss"], labels= {
#     "months": "month_name"
# })
# lineplt.show()

# barplt = px.bar(df, x = "months", y = "collection")
# barplt.show()

# lineplt.write_html("plott2.html")
# lineplt.show()

# scatter = px.scatter(df, x= "months", y = "collection")
# scatter.show()

# histogram = px.histogram(df, x = "loss",nbins=10)
# histogram.show()

# corr= df.corr(numeric_only= True)
# a = px.imshow(corr,text_auto=True)
# a.show()

# a = px.imshow(df, text_auto= True)
# a.show()

# df = pd.DataFrame(data)
# df["date"] = pd.to_datetime(df["date"])
# a = px.line(df, x= "date", y= ["collection", "loss"])
# a.show()


#Bubble Chart

# a=px.scatter(
#     data1,
#     x="x",
#     y="y",
#     size="size"
# )
# a.show()

# data = {
#     "CourseCategory":["coding", "designing", "coding", "designing","coding"],
#     "Courses":["FSD","GD","Data Sci","Ui-UX","Java"],
#     "numofstudent":[10,12,32,40,20]
# }
# a = px.treemap(data,
#            path=["CourseCategory","Courses"],
#            values="numofstudent"
# )
# a.show()

# a = px.sunburst(data,
#            path=["CourseCategory","Courses"],
#            values="numofstudent"
# )
# a.show()

# fig = px.icicle(
#     data,
#     path=["CourseCategory"],
#     values="numofstudent"
# )
# fig.show()

# a = px.violin(data,
#            x="CourseCategory",
#         y="numofstudent"
# )
# a.show()

# fig = px.line_3d(data1,
#                  x="x",
#                  y="y",
#                  z="size")
# fig.show()

# fig = px.scatter_3d(data1,
#                  x="x",
#                  y="y",
#                  z="size")
# fig.show()

import plotly.graph_objects as go

# data1= {
#     "x":[10,20,30,40,50,60],
#     "y":[5,6,0,8,9,2],
#     "size":[12,15,32,45,16,18]
# }

# fig = go.Figure(
#     data=[go.Mesh3d(
#         x=[10,20,30,40,50,60],
#         y=[5,6,0,8,9,2],
#         z=[12,15,32,45,16,18]
#     )]
# )
# fig.show()

