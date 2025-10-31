'''import pandas as pd
from sklearn.linear_model import LinearRegression

data = {'Experience': [1, 2, 3, 4, 5],
        'Salary': [35000, 40000, 45000, 50000, 60000]}
df = pd.DataFrame(data)


x = df[['Experience']]
y = df['Salary']

model = LinearRegression()
model.fit(x, y)

print("predvidena plata za 6 godina iskustva:",model.predict([[6]])[0])
print("Koeficijent regresije", model.coef_[0])
print("intercept", model.intercept_)'''


'''import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([0, 0, 0, 1, 1, 1])

model= LogisticRegression()
y=model.fit(X,y)

print("Vjerojatnoca da student uci 2 i po sata prije ispita: da prode test", model.predict_proba([[2.5]])[0][1])
print("Predvideni ishod",model.predict([[2.5]])[0])'''

'''from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error
import pandas as pd

data = {'Experience': [1, 2, 3, 4, 5],
        'Salary': [35000, 40000, 45000, 50000, 60000]}
df = pd.DataFrame(data)

x = df[['Experience']]
y = df['Salary']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.4, random_state=42)

tree= DecisionTreeRegressor(random_state=42)
tree.fit(x_train,y_train)

y_pred_train= tree.predict(x_train)
y_pred_test= tree.predict(x_test)

print("MSE za trening skup:", mean_squared_error(y_train, y_pred_train))
print("MSE za test skup:", mean_squared_error(y_test, y_pred_test))'''

'''import pandas as pd

# Podaci
data = {
    'StudyTime': [2, 3, 4, 5, 6, 3],
    'SleepHours': [6, 5, 6, 7, 8, 4],
    'Passed': [0, 0, 1, 1, 1, 0]
}

# Kreiraj DataFrame
df = pd.DataFrame(data)
print(df)

x=df[['StudyTime', 'SleepHours']]
y=df['Passed']

from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

print("Broj trenina uzorka:", len(x_train))
print("Broj test uzorka:", len(x_test))

from sklearn.linear_model import LogisticRegression

model= LogisticRegression()
model.fit(x_train,y_train)

from sklearn.metrics import accuracy_score
y_pred= model.predict(x_test)
acc= accuracy_score(y_test, y_pred)
print("Predikcije", y_pred)
print("stvarne vrijednosti", list(y_test))
print("tocnost modela:", acc)'''


'''import pandas as pd
from sklearn.linear_model import LinearRegression

data={'Experience': [1, 3, 5, 7, 9],
      'Salary': [35000, 42000, 55000, 64000, 75000]}
df=pd.DataFrame(data)

x=df[['Experience']]
y=df['Salary']
model= LinearRegression()
model.fit(x,y)

print("predvidena plata za 6 godina iskustva:",model.predict([[6]])[0])
print("Koeficijent regresije", model.coef_[0])
print("intercept", model.intercept_)

from sklearn.metrics import r2_score

coefficient_of_determination = r2_score(y, model.predict(x))
print("Koeficijent determinacije:", coefficient_of_determination)
'''

'''import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

data = {'StudyHours': [1, 2, 3, 4, 5, 6],
        'Score': [35, 45, 50, 65, 70, 80]}
df = pd.DataFrame(data)

x = df[['StudyHours']]
y = df['Score']

model=LinearRegression()
model.fit(x,y)

print("predicted score for 5.5 study hours:", model.predict([[5.5]])[0])
print("koeficijent regresije:", model.coef_[0])
print("intercept:", model.intercept_)

y_pred = model.predict(x)
mse = mean_squared_error(y, y_pred)'''


'''import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


data = {'StudyHours': [2, 3, 4, 5, 6],
        'SleepHours': [5, 6, 6, 7, 8],
        'Score': [40, 50, 60, 70, 80]}
df = pd.DataFrame(data)

x=df[['StudyHours', 'SleepHours']]
y=df['Score']

model= LinearRegression()
model.fit(x,y)

print("predicted score for 5 study hours and 7 sleep hours:", model.predict([[5, 7]])[0])
print("koeficijent regresije:", model.coef_)
print("intercept:", model.intercept_)

y_pred = model.predict(x)
r2 = r2_score(y, y_pred)
print("koeficijent determinacije:", r2)'''

'''
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data = {'StudyTime': [2, 3, 4, 5, 6, 3],
        'SleepHours': [6, 5, 6, 7, 8, 4],
        'Passed': [0, 0, 1, 1, 1, 0]}
df = pd.DataFrame(data)

x = df[['StudyTime', 'SleepHours']]
y = df['Passed']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model = LogisticRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
acc = accuracy_score(y_test, y_pred)
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", list(y_test))
print("Točnost modela:", acc)'''


'''from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X = [[1], [2], [3], [4], [5], [6]]
# 0 = nije prošao, 1 = prošao
y = [0, 0, 0, 1, 1, 1]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred= model.predict(X_test)

print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", y_test)
print("Točnost modela:", accuracy_score(y_test, y_pred))'''


'''from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeRegressor

X = [[30, 80], [20, 60], [25, 75], [35, 90]]
# 1 = vruć dan, 0 = nije
y = [1, 0, 0, 1]

model= DecisionTreeRegressor(random_state=42)
model.fit(X,y)

y_pred= model.predict([[22,70], [33,85]])
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", [0,1])
print("Točnost modela:", accuracy_score([0,1], [round(pred) for pred in y_pred]))'''

'''from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# [težina (g), boja (0=zelena, 1=crvena)]
X = [[150, 0], [170, 1], [130, 0], [180, 1]]
# 0 = jabuka, 1 = jagoda
y = [0, 1, 0, 1]
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

y_pred= model.predict([[160, 0], [140, 1]])
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", [0, 1])
print("Točnost modela:", accuracy_score([0, 1], y_pred))'''

'''
import pandas as pd
from sklearn.metrics import r2_score
from sklearn.linear_model import LinearRegression

data_lr = {
    'StudyTime': [1, 2, 3, 4, 5, 6],
    'SleepHours': [8, 7, 6, 6, 5, 5],
    'Score': [55, 60, 65, 70, 75, 80]
}
df_lr = pd.DataFrame(data_lr)

x=df_lr[['StudyTime', 'SleepHours']]
y=df_lr['Score']

model_lr = LinearRegression()
model_lr.fit(x, y)

print("Koeficijent regresije:", model_lr.coef_)
print("Intercept:", model_lr.intercept_)

y_pred = model_lr.predict(x)
r2 = r2_score(y, y_pred)
print("Koeficijent determinacije:", r2)'''


'''import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data_log = {
    'StudyTime': [2, 3, 4, 5, 6, 7],
    'SleepHours': [5, 6, 5, 7, 8, 6],
    'Passed': [0, 0, 0, 1, 1, 1]
}

df_log = pd.DataFrame(data_log)
print(df_log)

x = df_log[['StudyTime', 'SleepHours']]
y = df_log['Passed']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model = LogisticRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", list(y_test))
print("Točnost modela:", accuracy_score(y_test, y_pred))

new_student =([[5, 7]])
prediction = model.predict(new_student)
print("Predikcija za novog učenika:", prediction)'''


'''import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data_tree = {
    'Sun': [1, 1, 0, 0, 1, 0],       # 1 = sunčano, 0 = oblačno
    'Humidity': [70, 85, 90, 60, 75, 80],  # vlaga u %
    'Windy': [0, 1, 0, 1, 0, 1],     # 0 = nema vjetra, 1 = vjetrovito
    'GoOut': [1, 0, 0, 0, 1, 0]      # 1 = ide van, 0 = ne ide van
}

df_tree = pd.DataFrame(data_tree)
print(df_tree)

x=df_tree[['Sun', 'Humidity', 'Windy']]
y=df_tree['GoOut']

model= DecisionTreeClassifier(random_state=42)
model.fit(x,y)

new_data_features = [[1, 80, 0]]
predictions = model.predict(new_data_features)
print("Predikcije za nove podatke:", predictions)

print("Accuracy na trening skupu:", accuracy_score(y, model.predict(x)))'''


'''import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


data_rf = {
    'Age': [25, 30, 35, 40, 45, 50, 55, 60],
    'BloodPressure': [120, 125, 130, 135, 140, 150, 160, 170],
    'Sugar': [85, 90, 95, 100, 110, 120, 130, 145],
    'Ill': [0, 0, 0, 1, 1, 1, 1, 1]
}

df_rf = pd.DataFrame(data_rf)
print(df_rf)

x=df_rf[['Age', 'BloodPressure', 'Sugar']]
y=df_rf['Ill']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model= RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(x_train,y_train)


new_patient = [[42, 138, 105]]
prediction = model.predict(new_patient)
print("Predikcija za novog pacijenta:", prediction)


print("Accuracy na trening skupu:", accuracy_score(y_train, model.predict(x_train)))'''


'''import pandas as pd
from sklearn.naive_bayes import GaussianNB

data_nb = {
    'HasLink': [1, 1, 0, 0, 1, 0, 1, 0],     # 1 = email sadrži link
    'HasMoneyWords': [1, 0, 1, 0, 1, 0, 1, 0],  # 1 = sadrži riječi poput "money", "offer"
    'EmailLength': [120, 80, 60, 200, 140, 180, 100, 220],  # broj riječi
    'Spam': [1, 0, 1, 0, 1, 0, 1, 0]  # 1 = spam, 0 = normalan email
}

df_nb = pd.DataFrame(data_nb)
print(df_nb)

x=df_nb[['HasLink', 'HasMoneyWords', 'EmailLength']]
y=df_nb['Spam']

model= GaussianNB()
model.fit(x,y)

new_model = [[1, 1, 150]]
prediction = model.predict(new_model)
print("Predikcija za novi email:", prediction)'''


'''
import pandas as pd
from sklearn.metrics import r2_score 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data={'Experience': [1, 3, 5, 7, 9, 11, 13],
       'Salary': [35000, 42000, 55000, 64000, 75000, 85000, 95000]}

df=pd.DataFrame(data)
print(df)

x=df[['Experience']]
y=df['Salary']

model= LinearRegression()
model.fit(x,y)

prediction = model.predict([[6]])
print("Predvidena plata za 6 godina iskustva:", prediction[0])

print("Koeficijent regresije:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Koeficijent determinacije:", r2_score(y, model.predict(x)))

import matplotlib.pyplot as plt

plt.scatter(df['Experience'], df['Salary'], color='blue')
plt.plot(df['Experience'], model.predict(x), color='red')
plt.xlabel('Godine iskustva')
plt.ylabel('Plata')
plt.title('Regresija: Plata u odnosu na godine iskustva')
plt.show()

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.4, random_state=42)

model= LinearRegression()
model.fit(x_train,y_train)

y_train_pred= model.predict(x_train)
y_test_pred= model.predict(x_test)

r2_train= r2_score(y_train, y_train_pred)
r2_test= r2_score(y_test, y_test_pred)

print("R^2 na trening skupu:", r2_train)
print("R^2 na test skupu:", r2_test)'''


'''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data_new={'Experience': [1, 3, 5, 7, 9],
           'Education': [12, 14, 16, 16, 18],
           'Salary': [35000, 42000, 55000, 64000, 75000]}

df_new=pd.DataFrame(data_new)
print(df_new)

x=df_new[['Experience', 'Education']]
y=df_new['Salary']

model=LinearRegression()
model.fit(x,y)

print("Predvidena plata za 6 godina iskustva i 16 godina obrazovanja:", model.predict([[6, 16]])[0])
print("Koeficijent regresije za 6 godina iskustva:", model.coef_[0])
print("Koeficijent regresije za 16 godina obrazovanja:", model.coef_[1])

y_pred = model.predict(x)
r2 = r2_score(y, y_pred)
print(f"R-squared value = {r2}")'''



'''import pandas as pd
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

data_svm = {
    'StudyTime': [2, 3, 4, 5, 6, 7],
    'SleepHours': [5, 6, 5, 7, 8, 6],
    'Passed': [0, 0, 0, 1, 1, 1]
}

df_svm = pd.DataFrame(data_svm)
print(df_svm)

x = df_svm[['StudyTime', 'SleepHours']]
y = df_svm['Passed']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model = SVC(kernel='linear')
model.fit(x_train, y_train)

print(model.predict([[4.5, 6]]))
y_pred = model.predict(x_test)
print("Predikcije:", y_pred)'''


'''import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

data_rf = {
    'Sun': [1, 1, 0, 0, 1, 0],
    'Humidity': [70, 85, 90, 60, 75, 80],
    'Windy': [0, 1, 0, 1, 0, 1],
    'GoOut': [1, 0, 0, 0, 1, 0]
}

df_rf = pd.DataFrame(data_rf)
print(df_rf)
x=df_rf[['Sun', 'Humidity', 'Windy']]
y=df_rf['GoOut']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
print("Predikcije:", y_pred)
print("Tačnost modela:", accuracy_score(y_test, y_pred))'''

'''import pandas as pd
from sklearn.naive_bayes import GaussianNB


data_nb = {
    'HasOffer': [1, 0, 1, 0, 1],
    'ContainsFree': [1, 0, 0, 1, 1],
    'LongEmail': [1, 1, 0, 0, 0],
    'Spam': [1, 0, 1, 0, 1]
}

df_nb = pd.DataFrame(data_nb)
print(df_nb)
x=df_nb[['HasOffer', 'ContainsFree', 'LongEmail']]
y=df_nb['Spam']

model= GaussianNB()
model.fit(x,y)

new_email = [[1, 0, 1]]
print("Predikcija za novi email:", model.predict(new_email))'''

'''
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data_knn = {
    'Age': [25, 30, 35, 40, 45, 50],
    'Exercise': [2, 3, 4, 1, 2, 4],
    'Healthy': [0, 1, 1, 0, 0, 1]
}


df_knn = pd.DataFrame(data_knn)
print(df_knn)
x=df_knn[['Age', 'Exercise']]
y=df_knn['Healthy']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(x_train, y_train)

new_data = [[37, 3]]
print("Predikcija za novu osobu:", model.predict(new_data))
print("Tačnost modela:", accuracy_score(y_test, model.predict(x_test)))'''


'''import pandas as pd
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 📊 Dataset
data_svm = {
    'Age': [20, 25, 30, 35, 40, 45, 50, 55],
    'Income': [25, 30, 50, 55, 65, 70, 90, 95],  # u hiljadama
    'Buys': [0, 0, 0, 1, 1, 1, 1, 1]  # 1 = kupuje, 0 = ne kupuje
}

df_svm = pd.DataFrame(data_svm)
print(df_svm)

# 🧩 Feature i target
x = df_svm[['Age', 'Income']]
y = df_svm['Buys']

# ✂️ Train-test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

# ⚙️ SVM model
model = SVC(kernel='linear')
model.fit(x_train, y_train)

# 🔮 Predikcija
y_pred = model.predict(x_test)
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", y_test.values)
print("Tačnost modela:", accuracy_score(y_test, y_pred))

# 💡 Testiraj s novim podatkom
new_customer = [[37, 60]]
print("Predikcija za novog kupca:", model.predict(new_customer))'''


'''import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


data_lr = {
    'StudyHours': [1, 2, 3, 4, 5, 6],
    'SleepHours': [5, 6, 6, 7, 8, 8],
    'Score': [40, 45, 55, 65, 75, 85]
}

df_lr = pd.DataFrame(data_lr)
print(df_lr)
x = df_lr[['StudyHours', 'SleepHours']]
y = df_lr['Score']


model_lr = LinearRegression()
model_lr.fit(x, y)

print("Predicted score for 4.5 study hours and 7 sleep hours:", model_lr.predict([[4.5, 7]])[0])
print("R^2 score:", r2_score(y, model_lr.predict(x)))'''



'''import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data_log = {
    'StudyTime': [1, 2, 3, 4, 5, 6],
    'SleepHours': [4, 5, 6, 6, 7, 8],
    'Passed': [0, 0, 0, 1, 1, 1]
}


df_log = pd.DataFrame(data_log)
print(df_log)
x = df_log[['StudyTime', 'SleepHours']]
y = df_log['Passed']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

model_log = LogisticRegression()
model_log.fit(x_train, y_train)

print("Upredikcija za 3.5 sata učenja i 6 sati spavanja:", model_log.predict([[3.5, 6]])[0])
print("Točnost modela:", accuracy_score(y_test, model_log.predict(x_test)))'''


'''
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = {
    'StudyHours': [2, 3, 4, 5, 6, 7, 8, 9],
    'SleepHours': [8, 7, 6, 6, 5, 5, 4, 3],
    'Score': [50, 55, 60, 65, 70, 75, 80, 85]
}

df = pd.DataFrame(data)

x = df[['StudyHours', 'SleepHours']]
y = df['Score']

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

model = LinearRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
print("Predikcije:", y_pred)
print("Stvarne vrijednosti:", y_test.values)
print("R^2 score:", r2_score(y_test, y_pred))

from sklearn.model_selection import  cross_val_score

scores = cross_val_score(model, x, y, cv=3, scoring='r2')
print("Cross-validation scores:", scores)'''

'''
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data={'Cijena': [200, 150, 100, 80, 120, 220],
      'Kvaliteta': [8, 6, 4, 3, 5, 9],
      'Kupi': [1, 1, 0, 0, 0, 1]}

df = pd.DataFrame(data)
print(df)

X = df[['Cijena', 'Kvaliteta']]
y = df['Kupi']

model= DecisionTreeClassifier(random_state=42)
model.fit(X,y)

print("Predikcija za proizvod cijene 130 i kvalitete 6:", model.predict([[130, 6]]))
print("Točnost modela na trening skupu:", accuracy_score(y, model.predict(X)))'''


'''
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


data={'Cijena': [100, 150, 120, 200, 180, 90],
      'Kvaliteta': [8, 5, 7, 4, 9, 6],
      'Kupi': [1, 0, 1, 0, 1, 1]}

df = pd.DataFrame(data)
print(df)

from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
X = df[['Cijena', 'Kvaliteta']]
y = df['Kupi']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model.fit(X_train, y_train)

new_product = [[130, 6]]

print("Predikcija za proizvod cijene 130 i kvalitete 6:", model.predict(new_product))
print("Točnost modela na test skupu:", accuracy_score(y_test, model.predict(X_test)))'''


'''import pandas as pd
from sklearn.naive_bayes import GaussianNB

data={'HasOffer': [1, 0, 1, 0, 1, 0],
        'HasLink': [1, 0, 1, 0, 0, 1],
        'LongEmail': [1, 1, 0, 0, 0, 1],
        'Spam': [1, 0, 1, 0, 0, 1]}

df = pd.DataFrame(data)
print(df)

X = df[['HasOffer', 'HasLink', 'LongEmail']]
y = df['Spam']

model= GaussianNB()
model.fit(X, y)

new_email = [[1, 0, 1]]
print("Predikcija za novi email:", model.predict(new_email))'''



'''import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data={'Age': [25, 30, 35, 40, 45, 50,],
      'Exercise': [2, 3, 4, 1, 2, 4,],
      'Healthy': [0, 1, 1, 0, 0, 1,]}

df = pd.DataFrame(data)
print(df)

X = df[['Age', 'Exercise']]
y = df['Healthy']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

new_person = [[37, 3]]

print("Predikcija za novu osobu:", model.predict(new_person))
print("Točnost modela na test skupu:", accuracy_score(y_test, model.predict(X_test)))'''