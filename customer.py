from sklearn.tree import DecisionTreeClassifier
X =[[8,4500,0],[1,500,2],[5,2800,0],[2,900,1],[7,4000,0],[1,700,3],[6,3500,0],[2,800,2]]
Y = ["NO","YES","NO","YES","NO","YES","NO","YES"]
model= DecisionTreeClassifier()
model.fit(X,Y)
new_customer = [[1,600,2]]
prediction = model.predict(new_customer)
print("Customer Chrum Prediction:",prediction[0])