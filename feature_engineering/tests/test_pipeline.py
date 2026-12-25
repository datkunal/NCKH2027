"""Independent correctness checks. Synthetic arrays below are unit fixtures only."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/nckh2027-matplotlib')
import sys
import unittest
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from data_pipeline import temporal_align,sha256
from modeling import grouped_splits,dml_estimate
from dag import verify_acyclic,EDGES
OUT=ROOT/'outputs/regularization_feature_engineering'

class AlignmentTests(unittest.TestCase):
    def test_calendar_gaps_and_province_separation(self):
        # Never turn 2016 -> 2018 into a next-year pair, nor cross provinces.
        p=pd.DataFrame(dict(province_id=['A']*3+['B']*3,province_name=['a']*3+['b']*3,region=['CH']*6,year=[2015,2016,2018,2015,2016,2017],invest_state=[1]*6,invest_total=[4]*6,grdp_real=[100,110,150,200,220,242],grdp_growth_index=[105,110,120,105,110,110],has_preliminary=[0]*6))
        a=temporal_align(p)
        self.assertTrue(pd.isna(a.loc[(a.province_id=='A')&(a.treatment_year==2016),'outcome'].iloc[0]))
        self.assertTrue(pd.isna(a.loc[(a.province_id=='A')&(a.treatment_year==2018),'covariate_year'].iloc[0]))
        self.assertAlmostEqual(a.loc[(a.province_id=='B')&(a.treatment_year==2016),'outcome'].iloc[0],10)

    def test_grouped_folds(self):
        g=np.repeat(np.arange(63),8)
        for seed in [20261225,20261226]:
            tests=[]
            for tr,te in grouped_splits(g,3,seed):
                self.assertTrue(set(g[tr]).isdisjoint(g[te]));tests.extend(te.tolist())
            self.assertEqual(sorted(tests),list(range(504)))

    def test_score_and_cluster_se_independent_statsmodels(self):
        rng=np.random.default_rng(45)
        v=rng.normal(size=120);u=2*v+rng.normal(size=120);g=np.repeat(np.arange(20),6)
        result=dml_estimate(u,v,g)
        ref=sm.OLS(u,v[:,None]).fit(cov_type='cluster',cov_kwds={'groups':g,'use_correction':True})
        self.assertAlmostEqual(result['estimate'],ref.params[0],places=12)
        self.assertAlmostEqual(result['standard_error'],ref.bse[0],places=12)

    def test_acyclic_and_detect_cycle(self):
        verify_acyclic(EDGES)
        with self.assertRaises(AssertionError):verify_acyclic([('a','b'),('b','a')])

class OutputTests(unittest.TestCase):
    def test_all_experiments_and_shared_residuals(self):
        c=pd.read_csv(OUT/'experiment_comparison.csv')
        self.assertEqual(set(c.experiment),{f'E{i}' for i in range(1,7)})
        p=pd.read_csv(OUT/'oof_predictions.csv')
        self.assertEqual(len(p),504*3*2)
        for seed,g in p.groupby('seed'):
            base=g[g.feature_set=='full'].sort_values('row_id')
            for method,h in g.groupby('feature_set'):
                h=h.sort_values('row_id')
                np.testing.assert_allclose(h.reference_outcome_residual,base.outcome_residual,atol=1e-12)
                np.testing.assert_allclose(h.reference_treatment_residual,base.treatment_residual,atol=1e-12)
                calc=np.mean((h.reference_outcome_residual-h.cf_partial_slope*h.reference_treatment_residual)**2)
                results=pd.read_csv(OUT/'causal_forest_results.csv')
                recorded=results[(results.seed==seed)&(results.feature_set==method)].r_loss.iloc[0]
                self.assertAlmostEqual(calc,recorded,places=10)

    def test_dataset_alignment_and_formula_independently(self):
        d=pd.read_csv(OUT/'engineered_dataset.csv')
        p=pd.read_csv(ROOT/'data/input/panel_clean.csv')
        self.assertEqual(len(d),504);self.assertFalse(d.duplicated(['province_id','treatment_year']).any())
        self.assertTrue((d.outcome_year==d.treatment_year+1).all())
        self.assertTrue((d.covariate_year==d.treatment_year-1).all())
        ref=p.set_index(['province_id','year'])
        for _,r in d.iterrows():
            now=ref.loc[(r.province_id,r.treatment_year)];nxt=ref.loc[(r.province_id,r.outcome_year)]
            self.assertAlmostEqual(r.treatment,100*now.invest_state/now.invest_total,places=10)
            self.assertAlmostEqual(r.outcome,nxt.grdp_growth_index-100,places=10)
            lag=ref.loc[(r.province_id,r.covariate_year)]
            self.assertAlmostEqual(r.lag__urbanization_rate,lag.urbanization_rate,places=10)
            self.assertAlmostEqual(r.lag__log1p_grdp_real_pc,np.log1p(lag.grdp_real_pc),places=10)
        self.assertTrue(np.isfinite(d.select_dtypes('number')).all().all())
        selections=json.loads((OUT/'selected_features.json').read_text())
        cols=selections['recommended_causal_forest_inputs']
        self.assertTrue(set(selections['mandatory_controls'])<=set(cols))
        self.assertTrue(set(selections['potential_moderators'])<=set(cols))
        self.assertFalse({'treatment','outcome','invest_state','invest_total','grdp_real_t','grdp_real_next'}&set(cols))

    def test_lagged_candidates_not_future_values(self):
        # Verify all 93 economic candidate columns against an independent exact-year lookup.
        a=pd.read_csv(OUT/'aligned_dataset_audit.csv')
        x=pd.read_csv(OUT/'candidate_features_unimputed.csv')
        dictionary=pd.read_csv(OUT/'data_dictionary.csv')
        raw=pd.read_csv(ROOT/'data/input/panel_clean.csv').set_index(['province_id','year'])
        for _,info in dictionary[dictionary.feature_name.str.startswith('lag__')].iterrows():
            vals=[]
            for _,r in a.iterrows():
                p=raw.loc[(r.province_id,int(r.treatment_year)-1)]
                if ';' in info.original_feature:
                    numerator,denominator=info.original_feature.split(';');val=100*p[numerator]/p[denominator] if p[denominator]>0 else np.nan
                else:
                    val=p[info.original_feature]
                    if info.transformation.startswith('log1p'):val=np.log1p(val) if val>=0 else np.nan
                    elif info.transformation.startswith('sign('):val=np.sign(val)*np.log1p(abs(val))
                vals.append(val)
            np.testing.assert_allclose(x[info.feature_name],vals,rtol=1e-10,atol=1e-10,equal_nan=True)

    def test_original_snapshot_unchanged(self):
        manifest=json.loads((OUT/'run_manifest.json').read_text())
        original=ROOT.parent/'original_data_process'
        for name,digest in manifest['original_snapshot_sha256'].items():
            self.assertEqual(sha256(original/name),digest,name)
        for name,digest in manifest['input_sha256'].items():
            self.assertEqual(sha256(ROOT/'data/input'/name),digest)

    def test_required_deliverables_and_real_pdf(self):
        from pypdf import PdfReader
        files=['engineered_dataset.csv','data_dictionary.csv','feature_selection_results.csv','selected_features.json','feature_engineering_metrics.csv','dml_results.csv','causal_forest_results.csv','experiment_comparison.csv','economic_interpretation.md','feature_engineering_report.md','feature_engineering_report.pdf','dag/initial_dag.png','dag/final_dag.png','dag/final_dag.pdf','dag/dag_source.dot','dag/dag_edges.csv','dag/dag_nodes.csv','dag/dag_explanation.md']
        for name in files:self.assertTrue((OUT/name).is_file(),name)
        pdf=PdfReader(OUT/'feature_engineering_report.pdf')
        text='\n'.join(p.extract_text() for p in pdf.pages)
        self.assertGreater(len(pdf.pages),3)
        self.assertIn('504',text);self.assertIn('Tài liệu tham khảo',text)

if __name__=='__main__':unittest.main(verbosity=2)
