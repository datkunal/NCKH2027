import pandas as pd
from sklearn.linear_model import LassoCV
from sklearn.model_selection import GroupKFold
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("https://raw.githubusercontent.com/datkunal/NCKH2027/regularization/feature_engineering/outputs/regularization_feature_engineering_phase2/engineered_dataset_before_imputation.csv")

# Biến đầu vào: bỏ biến vùng vì không đổi theo thời gian
features = [c for c in df.columns if c.startswith(("lag__", "treatment_year_"))]

# Fixed effects: trừ trung bình của từng tỉnh
cols = ["treatment", "outcome"] + features
within = df[cols] - df.groupby("province_id")[cols].transform("mean")

# Chia 5 phần, mỗi tỉnh nằm trọn trong một phần
folds = list(GroupKFold(n_splits=5).split(within, groups=df["province_id"]))

def chay_lasso(target):
    dem = pd.Series(0, index=features)
    for train, test in folds:
        X = within[features].iloc[train]
        y = within[target].iloc[train]
        X = SimpleImputer(strategy="median").fit_transform(X)   # chỉ học từ phần train
        X = StandardScaler().fit_transform(X)
        inner = list(GroupKFold(n_splits=3).split(X, groups=df["province_id"].iloc[train]))
        model = LassoCV(cv=inner, max_iter=50000).fit(X, y)
        dem += (abs(model.coef_) > 1e-6).astype(int)
    return dem

ket_qua = pd.DataFrame({"chon_cho_D": chay_lasso("treatment"),
                        "chon_cho_Y": chay_lasso("outcome")})
ket_qua = ket_qua[~ket_qua.index.str.startswith("treatment_year_")]
print(ket_qua.sort_values(["chon_cho_D", "chon_cho_Y"], ascending=False).to_string())
ket_qua.to_csv("lasso_fixed_effects.csv")
