import numpy as np, pandas as pd
from scipy import stats
from sklearn.linear_model import LassoCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

url = "https://raw.githubusercontent.com/datkunal/NCKH2027/regularization/feature_engineering/outputs/regularization_feature_engineering_phase2/full_before_imputation.csv"
df = pd.read_csv(url)
meta = ["province_id","province_name","region","covariate_year","treatment_year","outcome_year","treatment","outcome"]
all_f = [c for c in df.columns if c not in meta and not c.startswith("region_")]
g = df.province_id
w = df[["treatment","outcome"]+all_f] - df.groupby(g)[["treatment","outcome"]+all_f].transform("mean")
print(df.shape, len(all_f))

def dml(feats, learner, seed):
    ids = np.random.default_rng(seed).permutation(g.unique())
    fold_of = {p:i%5 for i,p in enumerate(ids)}
    f = g.map(fold_of).values
    res = {}
    for t in ["outcome","treatment"]:
        pred = np.zeros(len(df))
        for k in range(5):
            tr, te = f!=k, f==k
            imp, sc = SimpleImputer(strategy="median"), StandardScaler()
            X = sc.fit_transform(imp.fit_transform(w.loc[tr,feats]))
            Xt = sc.transform(imp.transform(w.loc[te,feats]))
            if learner=="lasso":
                cv = list(GroupKFold(3).split(X, groups=g[tr]))
                m = LassoCV(cv=cv, max_iter=100000)
            else:
                m = RandomForestRegressor(n_estimators=500, min_samples_leaf=5, max_features="sqrt", random_state=seed, n_jobs=-1)
            pred[te] = m.fit(X, w.loc[tr,t]).predict(Xt)
        res[t] = w[t].values - pred
    u, v = res["outcome"], res["treatment"]
    th = (u*v).sum()/(v*v).sum()
    s = pd.Series(v*(u-th*v)).groupby(g.values).sum()
    G = len(s); se = np.sqrt(G/(G-1)*(s**2).sum())/(v*v).sum()
    c = stats.t.ppf(.975, G-1)
    return th, th-c*se, th+c*se

sets = {"tat_ca_bien": all_f,
        "bo_2_bien_tre": [c for c in all_f if c not in ("lag__state_investment_share","lag__grdp_growth_index")]}
rows = [dict(bo_bien=n, mo_hinh=l, seed=s, **dict(zip(["he_so","ci_thap","ci_cao"], dml(f,l,s))))
        for n,f in sets.items() for l in ["lasso","rf"] for s in [1,2,3,4,5]]
r = pd.DataFrame(rows)
r.to_csv("dml_fixed_effects.csv", index=False)
print(r.round(3).to_string(index=False))
print(r.groupby(["bo_bien","mo_hinh"])[["he_so","ci_thap","ci_cao"]].mean().round(3))
