import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (mean_absolute_error,mean_squared_error,
                             root_mean_squared_error,
                             r2_score)
import pickle

# read csv file 
# ------------------

df=pd.read_csv("House_data.csv")

# Features
# ----------------

features=[
    "bedrooms",
    "bathrooms",
    "floors",
    "waterfront",
    "view",
    "condition"
]
# training and testing data 
# ---------------------------------

X=df[features]
y=df["price"]

X_train,X_test,y_train,y_test=train_test_split(X,
                                               y,
                                               test_size=0.2,
                                               random_state=42,
                                               )
# model
# -------------
model=RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train,y_train)

y_pred=model.predict(X_test)

# model analysis
# ---------------------

print("mean absolute error:",mean_absolute_error(y_test,y_pred))
print("mean squered error",mean_squared_error(y_test,y_pred))
print("root mean squered error",root_mean_squared_error(y_test,y_pred))
print("R2 score:",r2_score(y_test,y_pred))


with open("model.pkl","wb") as f:
    pickle.dump(model,f)

