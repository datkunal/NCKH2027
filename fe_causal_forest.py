import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from econml.grf import CausalForest

url = "https://raw.githubusercontent.com/datkunal/NCKH2027/regularization/feature_engineering/outputs/regularization_feature_engineering_phase2/full_before_imputation.csv"
df = pd.read_csv(url)
meta = ["province_id","province_name","region","covariate_year","treatment_year","outcome_year","treatment","outcome"]
feats = [c for c in df.columns if c not in meta and not c.startswith("region_")]
g = df.province_id.values
cols = ["treatment","outcome"]+feats
w = df[cols] - df.groupby("province_id")[cols].transform("mean")

def folds(idx, k, seed):
    ids = np.random.default_rng(seed).permutation(np.unique(g[idx]))
    for part in np.array_split(ids, k):
        te = np.isin(g[idx], part)
        yield idx[~te], idx[te]

def fill(A, tr, te):
    imp = SimpleImputer(strategy="median").fit(A.iloc[tr])
    return imp.transform(A.iloc[tr]), imp.transform(A.iloc[te])

def residual(tr, te, seed):
    X, Xt = fill(w[feats], tr, te)
    out = []
    for t in ["outcome","treatment"]:
        m = RandomForestRegressor(n_estimators=300, min_samples_leaf=5, max_features="sqrt", random_state=seed, n_jobs=-1)
        out.append(w[t].values[te] - m.fit(X, w[t].values[tr]).predict(Xt))
    return out

rows = []
all_idx = np.arange(len(df))
for seed in [1,2,3,4,5]:
    u, v = np.zeros(len(df)), np.zeros(len(df))
    tau = {"dac_diem_goc": np.zeros(len(df)), "da_tru_trung_binh": np.zeros(len(df))}
    for tr, te in folds(all_idx, 5, seed):
        u[te], v[te] = residual(tr, te, seed)
        ur, vr = np.zeros(len(df)), np.zeros(len(df))
        for a, b in folds(tr, 3, seed+100):
            ur[b], vr[b] = residual(a, b, seed)
        for name, A in [("dac_diem_goc", df[feats]), ("da_tru_trung_binh", w[feats])]:
            X, Xt = fill(A, tr, te)
            f = CausalForest(n_estimators=1000, min_samples_leaf=10, max_depth=5, random_state=seed)
            f.fit(X, vr[tr].reshape(-1,1), ur[tr])
            tau[name][te] = f.predict(Xt).ravel()
    for name, t in tau.items():
        Z = np.column_stack([v, v*(t-t.mean())])
        b = np.linalg.lstsq(Z, u, rcond=None)[0]
        e = u - Z@b
        bread = np.linalg.inv(Z.T@Z)
        S = np.array([Z[g==i].T@e[g==i] for i in np.unique(g)])
        G = len(S)
        se = np.sqrt(np.diag(bread@(S.T@S)@bread)*G/(G-1))[1]
        rows.append(dict(forest_chia_theo=name, seed=seed, calibration=b[1], se=se, tau_thap10=np.quantile(t,.1), tau_cao90=np.quantile(t,.9)))
r = pd.DataFrame(rows)
r.to_csv("cf_fixed_effects.csv", index=False)
print(r.round(3).to_string(index=False))
