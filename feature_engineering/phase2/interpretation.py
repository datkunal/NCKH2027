"""Explicit assumption graphs; variable-level causal review is not discovery."""
from pathlib import Path
import json,textwrap
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
from dag import verify_acyclic,initialize,draw
from design import CORE,REFERENCES

def build_dags(out,reviewed,spec):
    initialize(out)
    draw(out/'dag',True,len(reviewed[reviewed.phase2_eligible]))
    folder=out/'dag'
    nodes=[dict(node=r.feature_name,label=r.definition,role=r.causal_role,time=r.measurement_time,eligible=r.phase2_eligible,mandatory_economic_assumed=r.mandatory_economic_assumed,evidence_status=r.economic_reasoning_status) for r in reviewed.itertuples()]
    nodes += [dict(node='D',label='State investment share',role='treatment',time='t'),dict(node='Y',label='Total real GRDP growth',role='outcome',time='t+1'),dict(node='U',label='Unobserved province/time factors',role='latent confounder'),dict(node='M',label='Post-treatment infrastructure/productivity',role='excluded mediator')]
    edges=[]
    for r in reviewed[reviewed.feature_name.isin(CORE)].itertuples():
        for target in ['D','Y']:
            edges.append(dict(source=r.feature_name,destination=target,economic_mechanism=r.economic_reasoning,temporal_justification='t-1 precedes D(t) and Y(t+1)',evidence_source='indicator catalog definition; analyst design assumption; WB2035/WB2045 broad context only',evidence_status='PLAUSIBLE_NOT_VERIFIED',remaining_assumptions='role, exchangeability and absence of collider bias require mentor review; forced inclusion does not validate edge'))
    edges.extend(dict(source=a,destination=b,economic_mechanism=m,temporal_justification='assumed structural order',evidence_source='research hypothesis',evidence_status='PLAUSIBLE_NOT_VERIFIED',remaining_assumptions='unmeasured factors/mediation not identified') for a,b,m in [('U','D','Unobserved allocation conditions'),('U','Y','Unobserved growth conditions'),('D','Y','Target relationship'),('D','M','Potential transmission'),('M','Y','Potential transmission')])
    verify_acyclic([(e['source'],e['destination']) for e in edges])
    pd.DataFrame(nodes).to_csv(folder/'detailed_dag_nodes.csv',index=False)
    pd.DataFrame(edges).to_csv(folder/'detailed_dag_edges.csv',index=False)
    pd.DataFrame(edges).to_csv(folder/'dag_edges.csv',index=False)
    pd.DataFrame(nodes).to_csv(folder/'dag_nodes.csv',index=False)
    mapping=reviewed[['feature_name','economic_group','causal_role','phase2_eligible','mandatory_economic_assumed','mandatory_design','prespecified_moderator']].copy()
    mapping['detailed_node']=mapping.feature_name
    mapping['has_hypothesized_causal_edges']=mapping.feature_name.isin(CORE)
    mapping['unconnected_reason']=mapping.feature_name.map(lambda n:'' if n in CORE else 'No variable-specific causal edge claimed; role remains provisional/design/prognostic or quarantined')
    mapping.to_csv(folder/'variable_to_node_mapping.csv',index=False)
    dot=['digraph G {','rankdir=LR;','node [shape=box];']
    dot += [f'"{n["node"]}" [label={json.dumps(n["node"])}];' for n in nodes]
    dot += [f'"{e["source"]}" -> "{e["destination"]}" [style=dashed];' for e in edges]
    dot += ['}'];(folder/'detailed_dag_source.dot').write_text('\n'.join(dot))
    fig,axes=plt.subplots(1,2,figsize=(13,8))
    for ax,subset in zip(axes,[CORE[:5],CORE[5:]]):
        ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off');patches={};pos={}
        for i,name in enumerate(subset):
            pos[name]=(.24,.88-i*.16)
        pos.update(D=(.72,.75),Y=(.72,.29))
        for name,(x,y) in pos.items():
            width=.43 if name not in ['D','Y'] else .35
            label=name.replace('lag__','').replace('log1p_','log ').replace('_',' ')+('\n(t-1)' if name not in ['D','Y'] else '(t)' if name=='D' else '(t+1)')
            patch=FancyBboxPatch((x-width/2,y-.047),width,.094,boxstyle='round,pad=0.01',facecolor='#e7f0e9' if name not in ['D','Y'] else '#dbeafe',edgecolor='#334155',zorder=3);patches[name]=patch;ax.add_patch(patch)
            ax.text(x,y,'\n'.join(textwrap.wrap(label,26)),ha='center',va='center',fontsize=14,zorder=4)
        for source in subset:
            for target in ['D','Y']:
                ax.add_patch(FancyArrowPatch(pos[source],pos[target],patchA=patches[source],patchB=patches[target],shrinkA=3,shrinkB=4,arrowstyle='-|>',mutation_scale=10,color='#6b7280',linestyle='--',linewidth=.9,zorder=1))
        ax.text(.03,.02,'Dashed = causal hypothesis; not verified.\nOther candidates are mapped without forced edges.',fontsize=11)
    fig.suptitle('Detailed proposed DAG — protected economic core (two panels)',fontsize=15)
    fig.tight_layout();fig.savefig(folder/'detailed_dag.png',dpi=180);fig.savefig(folder/'detailed_dag.pdf');plt.close(fig)
    (folder/'dag_explanation.md').write_text('''# Phase 2 DAG and adjustment

High-level graph retains the Phase 1 causal assumptions. Detailed graph expands
the ten explicitly protected economic variables before selection. All new edges
are analyst hypotheses, not discovered from coefficients or source-proven facts.
No mandatory economic confounder has mentor approval. Variable-to-node mapping
includes all candidates and quarantine decisions, including unconnected nodes.

Candidate paths D <- development/population/structure/fiscal context -> Y and
D <- treatment history -> Y motivate protection. Adjusting the protected core
could block these paths only if the posited roles are correct; U -> D and U -> Y
remain unblocked. Region/year are retained but do not replace province FE.
Post-treatment M is excluded for total-effect interpretation. Hypothetical
colliders such as project/reporting selection are not observed controls; weak
proxy roles are not certified safe by lagging. Moderators are marked separately,
not represented as a causal node called treatment effect.

Both graph sources are editable. Directed cycles are checked. No edge is removed
because Lasso selected zero or added because selection frequency is high. The
final recommendation annotates selection status separately from causal edges.
''')
    refs=[dict(id=key,url=url,access='primary source accessed 2026-12-25',claim_scope='Broad definitions/development context; not variable-specific Vietnam causal identification') for key,url in REFERENCES.items()]
    pd.DataFrame(refs).to_csv(out/'verified_economic_references.csv',index=False)
    (out/'economic_source_notes.md').write_text('''# Additional primary economic sources

World Bank/MPI, Vietnam 2035 overview: the public report's development discussion
connects urban infrastructure, human capital and provincial fiscal allocation.
World Bank, Viet Nam 2045 institutions publication page: public assets, provincial
project selection, education/health and accountable local government matter for
development. These support broad contextual review, not estimated causal arrows
for each feature. Source URLs and access boundaries are in verified_economic_references.csv.

Government gazette metadata confirms Circular 20/2024/TT-BKHDT and links its
official statistical reporting attachments. Historical variable meaning in this
project is checked directly in the supplied GSO catalog. The 2025-effective
reporting regime is not retroactively asserted as historical data-vintage proof.
No unverified publication date or economic mechanism is filled as fact.
''')
