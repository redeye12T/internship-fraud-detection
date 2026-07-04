from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class DateFeatureExtractor(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()

        X["posting_date"] = pd.to_datetime(X["posting_date"])

        X["posting_year"] = X["posting_date"].dt.year
        X["posting_month"] = X["posting_date"].dt.month
        X["posting_day"] = X["posting_date"].dt.day
        X["posting_weekday"] = X["posting_date"].dt.weekday

        X.drop(columns=["posting_date"], inplace=True)

        return X