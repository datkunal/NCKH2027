"""Independent Phase 2 checks; synthetic fixtures used only for training-leakage tests."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/nckh2027-matplotlib')
import sys,json,hashlib,re,unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent;OUT=ROOT/'outputs/regularization_feature_engineering_phase2'
sys.path.insert(0,str(ROOT/'src'));sys.path.insert(0,str(HERE))
import modeling

class Phase2Tests(unittest.TestCase):
    def test_preservation(self):
        m=json.loads((OUT/'run_manifest.json').read_text())
        for folder,key in [(ROOT/'outputs/regularization_feature_engineering','phase1_sha256'),(ROOT.parent/'original_data_process','original_sha256')]:
            actual={str(p.relative_to(folder)):hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob('*') if p.is_file()}
            self.assertEqual(actual,m[key])
        self.assertEqual(hashlib.sha256((ROOT.parent/'reports/archive/feature_engineering_report_v1.pdf').read_bytes()).hexdigest(),m['reference_v1_sha256'])

    def test_sample_definitions_and_temporal_embargo(self):
        expected={'primary':504,'no_preliminary':384,'no_growth_discrepancies':496,'no_flagged_treatment_outcome_breaks':482,'missingness_40pct':504,'missingness_80pct':504,'temporal_holdout':126}
        for name,n in expected.items():
            f=OUT/name;p=pd.read_csv(f/'oof_predictions.csv');self.assertEqual(len(p),n*2*3)
            self.assertEqual(set(pd.read_csv(f/'experiment_comparison.csv').experiment),{f'E{i}' for i in range(1,7)})
            state=json.loads((f/'evaluation_state.json').read_text())
            for a in state['details']:
                self.assertTrue(set(a['train_rows']).isdisjoint(a['test_rows']))
                if name!='temporal_holdout':self.assertTrue(set(a['train_provinces']).isdisjoint(a['test_provinces']))
        s=json.loads((OUT/'temporal_holdout/evaluation_state.json').read_text());A=pd.read_csv(OUT/'aligned_dataset_phase2.csv')
        self.assertLessEqual(A.treatment_year.iloc[s['train_rows']].max(),2020)
        self.assertGreaterEqual(A.treatment_year.iloc[s['test_rows']].min(),2022)
        self.assertEqual(len(s['train_rows']),315)

    def test_exact_alignment_and_protected_quarantine(self):
        A=pd.read_csv(OUT/'engineered_dataset.csv');raw=pd.read_csv(ROOT/'data/input/panel_clean.csv').set_index(['province_id','year'])
        self.assertTrue((A.outcome_year==A.treatment_year+1).all());self.assertTrue((A.covariate_year==A.treatment_year-1).all())
        self.assertFalse(A.duplicated(['province_id','treatment_year']).any())
        self.assertTrue(np.isfinite(A.select_dtypes('number')).all().all())
        s=json.loads((OUT/'selected_features.json').read_text());q=set(s['quarantined']);protected=set(s['mandatory_controls'])
        for features in s['feature_sets'].values():
            self.assertTrue(protected<=set(features));self.assertFalse(q&set(features))
        for r in A.itertuples():
            now=raw.loc[(r.province_id,r.treatment_year)];future=raw.loc[(r.province_id,r.outcome_year)];lag=raw.loc[(r.province_id,r.covariate_year)]
            self.assertAlmostEqual(r.treatment,100*now.invest_state/now.invest_total,places=10)
            self.assertAlmostEqual(r.outcome,future.grdp_growth_index-100,places=10)
            self.assertAlmostEqual(r.lag__log1p_population,np.log1p(lag.population),places=10)
            self.assertAlmostEqual(r.lag__state_investment_share,100*lag.invest_state/lag.invest_total,places=10)

    def test_additional_land_indicator(self):
        A=pd.read_csv(OUT/'aligned_dataset_phase2.csv');X=pd.read_csv(OUT/'candidate_features_phase2.csv')
        obs=pd.read_csv(ROOT/'data/input/observations_clean.csv');land=obs[obs.indicator_id.eq('CT0009')].set_index(['province_id','year']).value
        expected=[100*land.loc[(r.province_id,int(r.covariate_year))]/r.rawlag__area_total for r in A.itertuples()]
        np.testing.assert_allclose(X.lag__agricultural_land_share,expected,rtol=1e-12)

    def test_inner_scaling_training_only(self):
        # A unit fixture, not a replacement for empirical results.
        cfg=json.loads((HERE/'config.json').read_text());cfg['alphas']=[.1,.02]
        X=pd.DataFrame({'a':np.arange(24.),'b':np.sin(np.arange(24.)),'forced':np.tile([0.,1.],12)},index=np.arange(100,124))
        y=np.cos(np.arange(24.));groups=np.repeat(np.arange(12),2);calls=[]
        original=modeling.fit_transform
        def spy(frame):
            result=original(frame);calls.append(set(frame.index));np.testing.assert_allclose(result[2].mean_,frame.mean().to_numpy(),rtol=1e-12);return result
        with patch.object(modeling,'fit_transform',side_effect=spy):modeling.select_task(X,y,groups,'lasso',cfg,77,['forced'])
        allowed=[set(X.index[tr]) for tr,te in modeling.grouped_splits(groups,3,77)]+[set(X.index)]
        self.assertEqual(calls,allowed)

    def test_pure_selection_frequency_and_stability(self):
        s=json.loads((OUT/'primary/evaluation_state.json').read_text());freq=pd.read_csv(OUT/'selection_frequency.csv');st=pd.read_csv(OUT/'pure_selection_stability.csv')
        for method in ['lasso','elastic_net']:
            selections=[set(a['details'][method]['outcome']['selected'])|set(a['details'][method]['treatment']['selected']) for a in s['details']]
            for r in freq[freq.method.eq(method)].itertuples():self.assertAlmostEqual(r.pure_union_frequency,np.mean([r.feature_name in a for a in selections]),places=12)
            recorded=st[(st.method==method)&st.task.eq('union')].pure_jaccard.iloc[0]
            self.assertAlmostEqual(recorded,modeling.jaccard_stability(selections),places=12)
        design=freq[freq.forced_design]
        self.assertTrue((design.pure_union_frequency<1).any(),'Forced insertion was conflated with automatic selection')

    def test_paired_loss_and_shared_reference(self):
        p=pd.read_csv(OUT/'primary/oof_predictions.csv');paired=pd.read_csv(OUT/'paired_r_loss.csv')
        for seed,a in p.groupby('seed'):
            ref=a[a.feature_set.eq('full')].sort_values('row_id')
            for method,b in a.groupby('feature_set'):
                b=b.sort_values('row_id');np.testing.assert_allclose(b.reference_outcome_residual,ref.outcome_residual,atol=1e-12);np.testing.assert_allclose(b.reference_treatment_residual,ref.treatment_residual,atol=1e-12)
        primary=pd.read_csv(OUT/'experiment_comparison.csv')
        for r in paired.itertuples():
            a=primary[primary.model.eq(r.model)].set_index('feature_set')
            self.assertAlmostEqual(r.paired_loss_difference,a.loc[r.feature_set,'r_loss']-a.loc['full','r_loss'],places=10)
            self.assertEqual(r.clusters,63);self.assertEqual(r.bootstrap_resamples,2000);self.assertFalse(r.formal_noninferiority)

    def test_fold_metrics_aggregate(self):
        p=pd.read_csv(OUT/'metrics_by_seed_fold.csv');base=pd.read_csv(OUT/'experiment_comparison.csv')
        a=p[p.scenario.eq('primary')]
        for r in base.itertuples():
            b=a[(a.model==r.model)&(a.feature_set==r.feature_set)]
            self.assertAlmostEqual(np.average(b.r_loss,weights=b.n),r.r_loss,places=10)

    def test_calibration_independent_regression(self):
        c=pd.read_csv(OUT/'cf_calibration_investigation.csv');original=pd.read_csv(OUT/'primary/causal_forest_results.csv')
        self.assertTrue((c.wls_equivalence_max_error<1e-9).all())
        for r in c.itertuples():
            a=original[(original.seed==r.seed)&(original.feature_set==r.feature_set)].iloc[0]
            self.assertAlmostEqual(r.original_calibration,a.calibration_slope,places=10)

    def test_dag_nodes_edges_acyclic(self):
        from dag import verify_acyclic
        edges=pd.read_csv(OUT/'dag/detailed_dag_edges.csv');nodes=pd.read_csv(OUT/'dag/detailed_dag_nodes.csv')
        verify_acyclic(list(zip(edges.source,edges.destination)))
        self.assertTrue(set(edges.source)|set(edges.destination)<=set(nodes.node))
        self.assertTrue(edges.evidence_status.str.contains('NOT_VERIFIED').all())

    def test_report_structure_fonts_and_outputs(self):
        from pypdf import PdfReader
        r=PdfReader(OUT/'feature_engineering_report_v2.pdf');text=' '.join(' '.join(p.extract_text() for p in r.pages).split())
        tex=(OUT/'feature_engineering_report_v2.tex').read_text()
        self.assertEqual(len(re.findall(r'\\section\{',tex)),18)
        for label in ['Giải thích.','Lưu ý.','Công việc tiếp theo.','Các công việc cần làm để hoàn thiện Feature Engineering','REQUIRES HUMAN CONFIRMATION']:
            self.assertIn(label,text)
        self.assertNotIn('Missing character',(OUT/'logs/xelatex_pass2.log').read_text())
        self.assertTrue((OUT/'feature_engineering_report_v2.tex').is_file())
        for file in ['full_before_imputation.csv','lasso_before_imputation.csv','elastic_net_before_imputation.csv','pure_selection_stability.csv','growth_discrepancies_8.csv','verified_economic_references.csv','dag/detailed_dag.pdf']:
            self.assertTrue((OUT/file).is_file())

if __name__=='__main__':unittest.main(verbosity=2)
