# from sklearn.preprocessing import LabelEncoder
# import pandas as pd
# df= pd.read_csv('V:\PYTHON\Machine Learning\sample_students.csv')
# df_label = df.copy()
# le = LabelEncoder()
# df_label['Gender_Encoded'] = le.fit_transform(df_label['gender'])
# df_label['Passed_Encoded'] = le.fit_transform(df_label['passed'])
# print('\nLabel Encoded Data')
# print(df_label[['name','gender','Gender_Encoded','passed','Passed_Encoded']])


# import pandas as pd
# from sklearn.preprocessing import StandardScaler, MinMaxScaler
# from sklearn.model_selection import train_test_split

# data = {
#     'StudyHours':[1,2,3,4,5],
#     'TestScore':[40,50,60,70,80]
# }
# df = pd.DataFrame(data)
# standard_scalar = StandardScaler()
# standard_scaled = standard_scalar.fit_transform(df)
# print("Standard Scalar Output:")
# print(pd.DataFrame(standard_scaled, columns=['StudyHours','TestScore']))


# minmax_scalar = MinMaxScaler()
# minmax_scaled = minmax_scalar.fit_transform(df)
# print("\n MinMax Scaled Output")
# print(pd.DataFrame(minmax_scaled, columns=['StudyHours','TestScore']))
# x= df[['StudyHours']]
# y=df[['TestScore']]
 
# x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.1,random_state=42)
# print("Training  Data")
# print(x_train)
# print("Test Data")
# print(x_test)


# SUPERVISED MACHINE LEARNING
#-- 1.REGRESSION
# -------LINEAR REGRESSION
# from sklearn.linear_model import LinearRegression
# x = [[1],[2],[3],[4],[5]]
# y=[40,50,60,70,80]
# model = LinearRegression()

# model.fit(x, y)
# hours = float(input("Enter how many hours you studies:"))
# predicted_marks = model.predict([[hours]])
# print(f"Based on your hours {hours} You may score around {predicted_marks}")

# -----2.CLASSIFICATION
# from sklearn.linear_model import LogisticRegression
# x = [[1],[2],[3],[4],[5]]
# y = [0, 0, 1, 1, 1]
# model = LogisticRegression()
# model.fit(x,y)
# hours = float(input("Enter how many hours you studies:"))
# result = model.predict([[hours]])[0]
# if result == 1:
#     print(f"Based on hours {hours} ,you are likely to Pass")
# else:
#     print(f"Based on hours {hours} ,you are likely to Fail")



# ----- 3.KNN
# from sklearn.neighbors import KNeighborsClassifier
# x = [
#     [180,7],
#     [200,7.5],
#     [250,8],
#     [300,8.5],
#     [330,9],
#     [360,9.5]
# ]
# y=[0,0,0,1,1,1]
# model = KNeighborsClassifier(n_neighbors = 3)
# model.fit(x,y)
# weight = float(input("Enter the Weight in grams:"))
# size =  float(input("Enter the size in cm:"))
# prediction = model.predict([[weight,size]])[0]
# if prediction == 0:
#     print("This is likely an Apple")
# else:
#     print("This is likely an Orange")



# ----4.DESICION TREE

# from sklearn.tree import DecisionTreeClassifier
# x = [
#     [7,2],
#     [8,3],
#     [9,8],
#     [10,9]
# ]
# y= [0,0,1,1]
# model = DecisionTreeClassifier()
# model.fit(x,y)
# size = float(input("Enter the fruit size in cm:"))
# shade = float(input("Enter the color shade (1-10):"))
# result  = model.predict([[size,shade]])[0]
# if result == 0:
#     print("This is likely an apple")
# else:
#     print("This is likely an orange")


# MASTERING MODEL EVALUATION
# ---- 1.classification matrix

# from sklearn.metrics import accuracy_score , precision_score, recall_score,f1_score
# y_true = [1,0,1,1,0,1,0]
# y_pred = [1,0,1,0,0,1,1]
# print("Accuracy: ", accuracy_score(y_true,y_pred))
# print("Precision: ", precision_score(y_true,y_pred))
# print("Recall: ", recall_score(y_true,y_pred))
# print("F1 score: ", f1_score(y_true,y_pred))

# ----2.confusion matrix

# from sklearn.metrics import confusion_matrix
# y_true = [1,0,1,1,0,1,0,0,1,0]
# y_pred = [1,0,1,0,0,1,1,0,1,0]

# cm = confusion_matrix(y_true,y_pred)
# print("confusion Matrix")
# print(cm)


# ----3.MEAN ABSOLUTE ERROR(MAE), MEAN SQUARD ERROR(MSE), ROOT MEAN SQUARE ERROR(RAME)
# from sklearn.metrics import mean_absolute_error,mean_squared_error
# import numpy as np

# real_score = [90,60,80,100]
# predicted_scores = [85,70,70,95]

# MAE = mean_absolute_error(real_score,predicted_scores)
# MSE = mean_squared_error(real_score,predicted_scores)

# RMSE = np.sqrt(MSE)

# print("MAE: On Average off by:",MAE)
# print("MSE: Squarad MIstake Value:",MSE)
# print("RSME: Final Realistic error:",RMSE)



























