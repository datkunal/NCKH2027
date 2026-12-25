"""Prespecified assumption diagrams; selection never changes causal edges."""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

NODES = {
 'C':('Pre-treatment context X(t-1)','Observed candidate adjustment set; roles unconfirmed'),
 'H':('Investment history D(t-1)','Historical treatment; conditions the one-year estimand'),
 'R':('Region + calendar','Mandatory design controls, not province fixed effects'),
 'U':('Unobserved province/time shocks','Latent; exchangeability not established'),
 'D':('State investment share D(t)','Continuous treatment, percentage points'),
 'M':('Infrastructure / productivity after D','Hypothesized mediators; excluded'),
 'Y':('Total real GRDP growth Y(t+1)','Official real-GRDP growth index minus 100')
}
EDGES = [
 ('C','D','Baseline conditions may influence allocation'),('C','Y','Baseline conditions may predict growth'),
 ('H','D','Persistence in investment allocation'),('H','Y','Carryover of earlier investment'),
 ('R','D','Regional allocation/common calendar conditions'),('R','Y','Regional growth/common calendar conditions'),
 ('U','D','Unobserved allocation drivers'),('U','Y','Unobserved growth drivers'),
 ('D','M','Potential infrastructure/productivity transmission'),('M','Y','Potential productive-capacity mechanism'),
 ('D','Y','Target total effect; direct component beyond displayed mediator')]

def verify_acyclic(edges):
    nodes={n for e in edges for n in e[:2]}
    incoming={n:0 for n in nodes}
    for a,b,*_ in edges: incoming[b]+=1
    todo=[n for n in nodes if incoming[n]==0]
    seen=[]
    while todo:
        a=todo.pop();seen.append(a)
        for src,dst,*_ in edges:
            if src==a:
                incoming[dst]-=1
                if incoming[dst]==0: todo.append(dst)
    assert len(seen)==len(nodes),'Directed cycle in proposed DAG'
    return seen

def draw(directory,final=False,n_selected=None):
    verify_acyclic(EDGES)
    directory.mkdir(parents=True,exist_ok=True)
    pos={'C':(.17,.79),'H':(.17,.50),'R':(.17,.20),'U':(.62,.94),'D':(.52,.49),'M':(.77,.25),'Y':(.91,.65)}
    fig,ax=plt.subplots(figsize=(13,7))
    ax.set_xlim(-.015,1.055);ax.set_ylim(.01,1.06);ax.axis('off')
    patches={}
    for key,(label,_) in NODES.items():
        x,y=pos[key]
        color='#fff1d6' if key in ['U','M'] else ('#dbeafe' if key in ['D','Y'] else '#e5f3ec')
        width=.235 if key in ['C','U'] else .22
        patches[key]=FancyBboxPatch((x-width/2,y-.055),width,.11,boxstyle='round,pad=0.01',facecolor=color,edgecolor='#374151',linewidth=1,zorder=3)
        ax.add_patch(patches[key])
        import textwrap
        text='\n'.join(textwrap.wrap(label,29))
        if key=='C' and final: text+=f'\n{n_selected} context inputs'
        ax.text(x,y,text,ha='center',va='center',fontsize=9,zorder=4)
    for a,b,_ in EDGES:
        curved = -.24 if (a,b) in [('H','Y'),('R','Y'),('C','Y')] else .0
        arrow=FancyArrowPatch(pos[a],pos[b],patchA=patches[a],patchB=patches[b],arrowstyle='-|>',mutation_scale=13,linewidth=1.3,linestyle='--',color='#6b7280',connectionstyle=f'arc3,rad={curved}',shrinkA=4,shrinkB=5,zorder=2)
        ax.add_patch(arrow)
    ax.set_title(('Final proposed DAG' if final else 'Initial assumption DAG')+' — province-year design',fontsize=15,pad=15)
    ax.text(.02,.045,'Dashed edges = plausible assumptions, NOT empirically verified.\nModerators: baseline urbanization, income/productivity, skills, investment intensity, industrial share.\nNo complete adjustment-set identification claim; post-treatment M is excluded.',fontsize=9,va='bottom')
    name='final_dag' if final else 'initial_dag'
    fig.savefig(directory/f'{name}.png',dpi=180,bbox_inches='tight')
    if final:fig.savefig(directory/'final_dag.pdf',bbox_inches='tight')
    plt.close(fig)

def initialize(out):
    directory=out/'dag'
    draw(directory)
    edges=pd.DataFrame([dict(source=a,destination=b,economic_mechanism=mech,temporal_justification='causes precede effects under proposed timing; not established by lagging alone',evidence_source='project proposal sections I, III.A, V; analyst hypothesis, not source-verified Vietnam causal evidence',evidence_status='PLAUSIBLE',assumptions='unconfoundedness/causal roles require domain review') for a,b,mech in EDGES])
    edges.to_csv(directory/'dag_edges.csv',index=False)
    pd.DataFrame([dict(node=k,label=v[0],role=v[1],economic_reasoning_status='PLAUSIBLE') for k,v in NODES.items()]).to_csv(directory/'dag_nodes.csv',index=False)
    dot=['digraph G {','rankdir=LR;','node [shape=box];']+[f'{k} [label={json.dumps(v[0])}];' for k,v in NODES.items()]+[f'{a} -> {b} [style=dashed];' for a,b,_ in EDGES]+['}']
    (directory/'dag_source.dot').write_text('\n'.join(dot))
    (directory/'dag_explanation.md').write_text('''# Giải thích DAG đề xuất

Đây là đồ thị giả định, không phải causal discovery. Tất cả cạnh nét đứt là
`PLAUSIBLE`, chưa được xác minh trong bối cảnh tỉnh Việt Nam. D là tỷ trọng đầu tư
Nhà nước tại t, Y là tăng trưởng GRDP thực tổng thể tại t+1. X đo tại t−1; H là
lịch sử treatment. M biểu diễn cơ chế hạ tầng/năng suất sau treatment: không kiểm
soát M khi nhắm tác động tổng. Mediator chưa được đo hoặc ước lượng trong pipeline.

Candidate adjustment set là các biến X(t−1), lịch sử đầu tư H, vùng và năm. Không
có economic confounder nào đã được xác nhận bắt buộc. Vùng và năm được giữ theo
thiết kế. Các đường D ← X → Y, D ← H → Y và D ← R → Y có thể được chặn nếu các
giả định DAG và đo lường đúng. D ← U → Y còn mở; năm/vùng không thay thế province
fixed effects và không giải quyết được confounding biến thiên theo tỉnh–năm.
Không tuyên bố adjustment set đầy đủ, positivity hay no-interference được xác lập.

Potential effect modifiers được đánh dấu riêng: đô thị hóa, GRDP thực/người,
tỷ lệ lao động qua đào tạo, đầu tư/GRDP và cơ cấu công nghiệp trước treatment.
Không vẽ cạnh “moderator → treatment effect” như một node DAG thông thường.

Nhóm kinh tế và từng biến được ánh xạ trong data_dictionary.csv và
variable_node_mapping.csv. Nhóm chỉ giúp giải thích; không chứng minh điều kiện
nhận dạng ở mức từng biến. Các biến chưa giải thích không được tự động gắn cạnh
riêng. Detailed DAG chỉ chứa các giả thuyết có cơ chế đã nêu; không khẳng định
chúng đúng vì biến có hệ số khác 0.

Initial và final DAG giữ cùng causal edges. Final chỉ bổ sung annotation số biến
đề xuất sau regularization. Không thêm/xóa cạnh từ hệ số hay tương quan.
Code kiểm tra directed cycles trước khi xuất. Các rủi ro: anticipated growth
ảnh hưởng quyết định đầu tư, public/private substitution, lịch sử treatment,
spillovers liên tỉnh, dữ liệu công bố hồi tố và biến bị bỏ sót.
''',encoding='utf-8')

def finalize(out,dictionary,recommended):
    n_context=sum(not c.startswith(('region_','treatment_year_')) and c!='lag__state_investment_share' for c in recommended)
    draw(out/'dag',True,n_context)
    mapping=dictionary[['feature_name','dag_node','causal_role']].copy()
    mapping['high_level_node']=mapping.feature_name.map(lambda n:'H' if n=='lag__state_investment_share' else ('R' if n.startswith(('region_','treatment_year_')) else 'C'))
    mapping['recommended']=mapping.feature_name.isin(recommended)
    mapping.to_csv(out/'dag/variable_node_mapping.csv',index=False)
    # Detailed assumptions for five prespecified moderators, not data-discovered edges.
    lines=['digraph Detailed {','rankdir=LR;','node [shape=box];','D [label="D(t)"]; Y [label="Y(t+1)"];']
    for i,name in enumerate(['urbanization(t-1)','real GRDP per capita(t-1)','trained labor(t-1)','investment/GRDP(t-1)','industry share(t-1)']):
        lines.extend([f'X{i} [label="{name}"];',f'X{i} -> D [style=dashed];',f'X{i} -> Y [style=dashed];'])
    lines+=['D -> Y [style=dashed];','}']
    (out/'dag/detailed_dag_source.dot').write_text('\n'.join(lines))
