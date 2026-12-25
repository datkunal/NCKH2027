"""Grouped nested selection, fixed downstream learners and honest OOS comparisons."""
import itertools
import warnings
import json
import numpy as np
import pandas as pd
from scipy.stats import t as student_t
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import ElasticNet, enet_path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.exceptions import ConvergenceWarning
from econml.grf import CausalForest

def grouped_splits(groups, folds, seed):
    groups = np.asarray(groups)
    ids = np.unique(groups).copy()
    np.random.default_rng(seed).shuffle(ids)
    for part in np.array_split(ids,folds):
        test = np.flatnonzero(np.isin(groups,part))
        train = np.flatnonzero(~np.isin(groups,part))
        assert set(groups[train]).isdisjoint(groups[test])
        yield train,test

def eligible(X,cfg,mandatory):
    return [c for c in X if c in mandatory or (X[c].isna().mean()<=cfg['max_missing_fraction'] and X[c].nunique()>1)]

def fit_transform(X):
    imp = SimpleImputer(strategy='median',keep_empty_features=True)
    scaler = StandardScaler()
    z = scaler.fit_transform(imp.fit_transform(X))
    return z,imp,scaler

def select_task(X,y,groups,method,cfg,seed,mandatory):
    """CV paths with fresh eligibility/imputation/scaling in every inner fold."""
    ratios = [1.] if method=='lasso' else cfg['elastic_net_l1_ratios']
    alphas = np.asarray(cfg['alphas'])
    errors = np.zeros((len(ratios),len(alphas)))
    failed=np.zeros_like(errors,dtype=bool)
    path_diagnostics=[]
    warning_count=0
    n_eval = 0
    for cv_fold,(tr,va) in enumerate(grouped_splits(groups,cfg['inner_folds'],seed)):
        cols = eligible(X.iloc[tr],cfg,mandatory)
        z,imp,scaler = fit_transform(X.iloc[tr][cols])
        zv = scaler.transform(imp.transform(X.iloc[va][cols]))
        mu,sd = np.mean(y[tr]),max(float(np.std(y[tr])),1e-12)
        target = (y[tr]-mu)/sd
        for j,rho in enumerate(ratios):
            with warnings.catch_warnings(record=True) as recorded:
                warnings.simplefilter('always',ConvergenceWarning)
                _,coef,gaps,iterations = enet_path(np.asfortranarray(z),target,l1_ratio=rho,alphas=alphas,max_iter=cfg['solver_max_iter'],tol=cfg['solver_tolerance'],return_n_iter=True)
            warning_count+=sum(issubclass(w.category,ConvergenceWarning) for w in recorded)
            for k,(gap,it) in enumerate(zip(gaps,iterations)):
                converged=bool(it<cfg['solver_max_iter'] or gap<=cfg['solver_tolerance']*1.01)
                failed[j,k]|=not converged
                path_diagnostics.append(dict(cv_fold=cv_fold,alpha=float(alphas[k]),l1_ratio=float(rho),dual_gap=float(gap),n_iter=int(it),converged=converged))
            pred = zv@coef*sd+mu
            errors[j] += ((y[va,None]-pred)**2).sum(axis=0)
        n_eval += len(va)
    errors /= n_eval
    errors[failed]=np.inf
    if not np.isfinite(errors).any():raise RuntimeError('All regularization candidates failed convergence')
    j,k = np.unravel_index(np.argmin(errors),errors.shape)
    cols = eligible(X,cfg,mandatory)
    z,imp,scaler = fit_transform(X[cols])
    mu,sd = float(np.mean(y)),max(float(np.std(y)),1e-12)
    fit = ElasticNet(alpha=float(alphas[k]),l1_ratio=float(ratios[j]),max_iter=cfg['solver_max_iter'],tol=cfg['solver_tolerance']).fit(z,(y-mu)/sd)
    if fit.n_iter_>=cfg['solver_max_iter']:raise RuntimeError('Chosen final regularization refit did not converge')
    coef = dict(zip(cols,fit.coef_.tolist()))
    chosen = [c for c in cols if abs(coef[c])>cfg['selection_tolerance']]
    hyper = dict(alpha=float(alphas[k]),l1_ratio=float(ratios[j]),inner_rmse=float(np.sqrt(errors[j,k])),n_selected=len(chosen),target_mean=mu,target_scale=sd,intercept_standardized=float(fit.intercept_),dual_gap=float(fit.dual_gap_),n_iter=int(fit.n_iter_),alpha_boundary=bool(k in [0,len(alphas)-1]),cv_solver_warning_count=warning_count,cv_nonconverged_combinations=int(failed.sum()))
    preprocessing = dict(features=cols,median=imp.statistics_.tolist(),mean=scaler.mean_.tolist(),scale=scaler.scale_.tolist(),target_mean=mu,target_scale=sd)
    coef_units = {c:float(b*sd/s) for c,b,s in zip(cols,fit.coef_,scaler.scale_)}
    return dict(selected=chosen,coefficients=coef,coefficients_input_units=coef_units,hyperparameters=hyper,preprocessing=preprocessing,cv_path_diagnostics=path_diagnostics)

def make_sets(X,y,d,g,cfg,seed,mandatory,moderators):
    full = eligible(X,cfg,mandatory)
    result,details = {'full':full},{}
    for method in ['lasso','elastic_net']:
        details[method] = {task:select_task(X,target,g,method,cfg,seed,mandatory) for task,target in [('outcome',y),('treatment',d)]}
        union = set(details[method]['outcome']['selected'])|set(details[method]['treatment']['selected'])|set(mandatory)|set(moderators)
        result[method] = [c for c in full if c in union]
    return result,details

def nuisance(train,test,y,d,cols,cfg,seed):
    imp = SimpleImputer(strategy='median',keep_empty_features=True)
    z = imp.fit_transform(train[cols])
    zv = imp.transform(test[cols])
    preds = []
    for target in [y,d]:
        model = RandomForestRegressor(**cfg['nuisance_forest'],random_state=seed)
        model.fit(z,target)
        preds.append(model.predict(zv))
    return preds

def dml_estimate(u,v,groups):
    denom = np.sum(v*v)
    if denom<=1e-12:
        raise ValueError('No residual treatment variation')
    theta = float(np.sum(v*u)/denom)
    scores = v*(u-theta*v)
    cluster_scores = pd.Series(scores).groupby(np.asarray(groups)).sum().values
    G = len(cluster_scores)
    se = float(np.sqrt(G/(G-1)*np.sum(cluster_scores**2)/denom**2))
    crit = student_t.ppf(.975,G-1)
    return dict(estimate=theta,standard_error=se,ci_low=theta-crit*se,ci_high=theta+crit*se,n_clusters=G,residual_treatment_variance=float(np.mean(v*v)),inference_status='province_cluster_sandwich; common/spatial shocks unhandled; exploratory')

def calibration(u,v,tau,groups):
    """Held-out linear calibration on shared reference residuals; diagnostic only."""
    import statsmodels.api as sm
    Z = np.column_stack([v,v*(tau-np.mean(tau))])
    if np.linalg.matrix_rank(Z)<2:
        return dict(calibration_slope=np.nan,calibration_se=np.nan,calibration_note='No variation in predicted effects')
    fit = sm.OLS(u,Z).fit(cov_type='cluster',cov_kwds={'groups':groups,'use_correction':True})
    return dict(calibration_slope=float(fit.params[1]),calibration_se=float(fit.bse[1]),calibration_note='clustered diagnostic; generated nuisance uncertainty and common shocks unhandled')

def evaluate(aligned,X,cfg,mandatory,moderators,out,log,outer_splits=None):
    y = aligned.outcome.to_numpy(float)
    d = aligned.treatment.to_numpy(float)
    g = aligned.province_id.to_numpy()
    n = len(X)
    coefficients,hyperparameters,fold_selection,preprocessing,regularization_metrics,solver_diagnostics = [],[],[],[],[],[]
    pred_rows,dml_rows,cf_rows,fold_rows,overlap_rows,importance_rows,cv_membership = [],[],[],[],[],[],[]
    all_top_details = []
    for repeat,seed in enumerate(cfg['seeds']):
        buffers = {method:dict(l=np.zeros(n),m=np.zeros(n),tau=np.zeros(n),theta_train=np.zeros(n),lasso_y=np.zeros(n),lasso_d=np.zeros(n)) for method in ['full','lasso','elastic_net']}
        selections_this_repeat=[]
        splits=list(grouped_splits(g,cfg['outer_folds'],seed)) if outer_splits is None else outer_splits
        active=np.sort(np.concatenate([te for tr,te in splits]))
        assert len(np.unique(active))==len(active)
        for fold,(tr,te) in enumerate(splits):
            log(f'seed={seed} outer fold={fold+1}/{cfg["outer_folds"]}: selection and inner cross-fitting')
            Xt,Xv = X.iloc[tr].reset_index(drop=True),X.iloc[te].reset_index(drop=True)
            yt,dt,gt = y[tr],d[tr],g[tr]
            sets,details = make_sets(Xt,yt,dt,gt,cfg,seed+fold,mandatory,moderators)
            all_top_details.append(dict(seed=seed,fold=fold,sets=sets,details=details,train_provinces=np.unique(g[tr]).tolist(),test_provinces=np.unique(g[te]).tolist(),train_rows=tr.tolist(),test_rows=te.tolist(),split_type='province_grouped' if outer_splits is None else 'historical_temporal'))
            selections_this_repeat.append(sets)
            for method in ['lasso','elastic_net']:
                for task,target in [('outcome',y),('treatment',d)]:
                    info = details[method][task]
                    hyperparameters.append(dict(seed=seed,fold=fold,method=method,task=task,**info['hyperparameters']))
                    preprocessing.append(dict(seed=seed,fold=fold,method=method,task=task,**info['preprocessing']))
                    solver_diagnostics.extend([dict(seed=seed,outer_fold=fold,method=method,task=task,**a) for a in info['cv_path_diagnostics']])
                    for feature,b in info['coefficients'].items():
                        coefficients.append(dict(seed=seed,fold=fold,method=method,task=task,feature_name=feature,coefficient_standardized=b,coefficient_input_units=info['coefficients_input_units'][feature],selected=feature in info['selected']))
                    pred = regularization_predict(info,Xv)
                    key = 'lasso_y' if task=='outcome' else 'lasso_d'
                    buffers[method][key][te] = pred
            for method,cols in sets.items():
                fold_selection.append(dict(seed=seed,fold=fold,method=method,features=cols))
            for index in te:
                cv_membership.append(dict(seed=seed,fold=fold,row_id=int(index),province_id=g[index],treatment_year=int(aligned.treatment_year.iloc[index])))
            # Obtain honest training residuals: rerun selection exclusively on each
            # inner training subset; no inner validation label enters its own selection.
            train_oof = {method:dict(l=np.zeros(len(tr)),m=np.zeros(len(tr))) for method in sets}
            for inner,(itr,iva) in enumerate(grouped_splits(gt,cfg['inner_folds'],seed+fold+101)):
                sub = Xt.iloc[itr].reset_index(drop=True)
                inner_sets,_ = make_sets(sub,yt[itr],dt[itr],gt[itr],cfg,seed+fold+inner+303,mandatory,moderators)
                for method,cols in inner_sets.items():
                    l,m = nuisance(Xt.iloc[itr],Xt.iloc[iva],yt[itr],dt[itr],cols,cfg,seed+inner)
                    train_oof[method]['l'][iva],train_oof[method]['m'][iva] = l,m
            for method,cols in sets.items():
                l,m = nuisance(Xt,Xv,yt,dt,cols,cfg,seed+fold)
                buffers[method]['l'][te],buffers[method]['m'][te] = l,m
                u,v = yt-train_oof[method]['l'],dt-train_oof[method]['m']
                train_est = dml_estimate(u,v,gt)
                buffers[method]['theta_train'][te] = train_est['estimate']
                imp = SimpleImputer(strategy='median',keep_empty_features=True)
                z,zv = imp.fit_transform(Xt[cols]),None
                zv = imp.transform(Xv[cols])
                forest = CausalForest(**cfg['causal_forest'],random_state=seed+fold)
                forest.fit(z,v.reshape(-1,1),u)
                tau = forest.predict(zv).reshape(-1)
                buffers[method]['tau'][te] = tau
                for c,weight in zip(cols,forest.feature_importances_):
                    importance_rows.append(dict(seed=seed,fold=fold,method=method,feature_name=c,importance=float(weight)))
                local = dml_estimate(y[te]-l,d[te]-m,g[te])
                fold_rows.append(dict(seed=seed,fold=fold,method=method,n_train=len(tr),n_test=len(te),n_features=len(cols),training_estimate=train_est['estimate'],heldout_score_estimate=local['estimate'],test_cf_mean=float(np.mean(tau))))
            log(f'seed={seed} fold={fold+1} complete; features='+str({k:len(v) for k,v in sets.items()}))
        yy,dd,gg=y[active],d[active],g[active]
        ref_u,ref_v = yy-buffers['full']['l'][active],dd-buffers['full']['m'][active]
        for method,buffer in buffers.items():
            b={k:value[active] for k,value in buffer.items()}
            u,v = yy-b['l'],dd-b['m']
            dml = dml_estimate(u,v,gg)
            metrics = dict(outcome_rmse=float(np.sqrt(mean_squared_error(yy,b['l']))),outcome_mae=float(mean_absolute_error(yy,b['l'])),treatment_rmse=float(np.sqrt(mean_squared_error(dd,b['m']))),treatment_mae=float(mean_absolute_error(dd,b['m'])),residual_treatment_sd=float(np.std(v)),residual_variance_fraction=float(np.var(v)/np.var(dd)))
            dml_rows.append(dict(seed=seed,feature_set=method,n=len(active),**dml,**metrics,r_loss=float(np.mean((ref_u-b['theta_train']*ref_v)**2)),estimand='PLR residual-variance-weighted partial slope per 1pp D',r_loss_note='heldout training theta and common full-feature reference residuals'))
            cf_rows.append(dict(seed=seed,feature_set=method,n=len(active),estimate=float(np.mean(b['tau'])),standard_error=np.nan,ci_low=np.nan,ci_high=np.nan,tau_sd=float(np.std(b['tau'])),tau_q10=float(np.quantile(b['tau'],.1)),tau_q50=float(np.median(b['tau'])),tau_q90=float(np.quantile(b['tau'],.9)),r_loss=float(np.mean((ref_u-b['tau']*ref_v)**2)),**metrics,**calibration(ref_u,ref_v,b['tau'],gg),estimand='sample mean conditional partial slopes per 1pp D; locally linear dose response assumption',inference_status='NA: library honesty is row-level, not province-cluster inference; exploratory'))
            for i in range(len(active)):
                pred_rows.append(dict(seed=seed,feature_set=method,row_id=int(active[i]),province_id=gg[i],treatment_year=int(aligned.treatment_year.iloc[active[i]]),outcome=yy[i],treatment=dd[i],outcome_hat=b['l'][i],treatment_hat=b['m'][i],outcome_residual=u[i],treatment_residual=v[i],reference_outcome_residual=ref_u[i],reference_treatment_residual=ref_v[i],cf_partial_slope=b['tau'][i],dml_training_slope=b['theta_train'][i]))
            overlap_rows.append(dict(seed=seed,feature_set=method,treatment_min=float(dd.min()),treatment_max=float(dd.max()),predicted_treatment_min=float(b['m'].min()),predicted_treatment_max=float(b['m'].max()),residual_treatment_q05=float(np.quantile(v,.05)),residual_treatment_q95=float(np.quantile(v,.95)),fraction_abs_residual_below_1pp=float(np.mean(abs(v)<1)),note='continuous treatment residual support only; no binary propensity or proven conditional overlap'))
            if method!='full':
                regularization_metrics.append(dict(seed=seed,method=method,outcome_rmse=float(np.sqrt(mean_squared_error(yy,b['lasso_y']))),treatment_rmse=float(np.sqrt(mean_squared_error(dd,b['lasso_d']))),outcome_mae=float(mean_absolute_error(yy,b['lasso_y'])),treatment_mae=float(mean_absolute_error(dd,b['lasso_d']))))
    tables = [('coefficients.csv',coefficients),('hyperparameters.csv',hyperparameters),('regularization_cv_solver_diagnostics.csv',solver_diagnostics),('outer_fold_metrics.csv',fold_rows),('oof_predictions.csv',pred_rows),('dml_results.csv',dml_rows),('causal_forest_results.csv',cf_rows),('overlap_diagnostics.csv',overlap_rows),('forest_feature_importance.csv',importance_rows),('fold_assignments.csv',cv_membership),('regularization_oof_metrics.csv',regularization_metrics)]
    for name,rows in tables:
        pd.DataFrame(rows).to_csv(out/name,index=False,na_rep='NA')
    return all_top_details,fold_selection,preprocessing,pd.DataFrame(dml_rows),pd.DataFrame(cf_rows)

def regularization_predict(info,X):
    p = info['preprocessing']
    a = X[p['features']].to_numpy(float)
    a = np.where(np.isnan(a),np.asarray(p['median']),a)
    z = (a-np.asarray(p['mean']))/np.asarray(p['scale'])
    b = np.asarray([info['coefficients'][c] for c in p['features']])
    return (z@b+info['hyperparameters'].get('intercept_standardized',0.))*p['target_scale']+p['target_mean']

def jaccard_stability(sets):
    values = [len(set(a)&set(b))/max(1,len(set(a)|set(b))) for a,b in itertools.combinations(sets,2)]
    return float(np.mean(values)) if values else np.nan
