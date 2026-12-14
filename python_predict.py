import pandas
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
data = pandas.read_csv('iphone_price.csv')
model = LinearRegression()
model.fit(data[['version']], data[['price']])
print(model.predict([[30]]))
plt.scatter(data['version'], data['price'])
plt.plot(data['version'],model.predict(data[['version']]))
plt.show()