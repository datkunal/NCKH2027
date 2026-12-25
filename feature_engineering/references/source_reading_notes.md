# Source reading and adaptation ledger

Checked 2026-12-25. No source establishes that the proposed Vietnam adjustment
set is causally sufficient. Public bibliographic/source checks transmitted no
provincial dataset to an external model or service.

| Source actually read | Locator and access | Apply | Adapt / do not transfer |
|---|---|---|---|
| Ahrens et al., local `02_Introduction_DML_Ahrens.pdf` | arXiv:2504.08324v2, header 12 Feb 2026; manuscript date 16 Feb 2026. §2.1 Example 2, printed p.11, equations (6)–(8); §2.3.1 pp.16–18; §2.3 cross-fitting discussion. Supplied PDF retained under `references/papers/`; temporary extracted text removed during final cleanup. | PLR partialling-out, two conditional-mean nuisances, orthogonal residual score and cross-fitting. | Group folds by province, nested selection, clustered score uncertainty; no assertion that orthogonality establishes exchangeability. Local v2 is used, not silently replaced by latest arXiv version. |
| Tang & Zhou (2025), local `12_Economic_Policy_Application_Tang_Zhou_2025.pdf` | DOI [10.3389/fenvs.2025.1608475](https://doi.org/10.3389/fenvs.2025.1608475). Authors verified on first page: Weixin Tang and Qihao Zhou. Read §4.1 pp.5–6; §4.2 controls; §4.3 and §5.1 pp.8–9, Table 2. Publisher HTML confirms publication 23 June 2025. | Lasso-CV and Elastic Net-CV as existing regularized nuisance methods in local-government panel applications. | Continuous share regression replaces binary policy treatment. Use foldwise medians instead of the paper's whole-panel interpolation. No claim to reproduce its causal findings or fixed-effects implementation. |
| Stetter, Mennig & Sauer (2022), author-produced accepted version | Publisher typeset full text is purchase-restricted. Actual relevant full text read in [TUM dissertation, Chapter 5](https://mediatum.ub.tum.de/doc/1662082/wfqixonyqdtvwmucwp8cp48rx.07a_dissertation_stetter_library_new.pdf): PDF pp.151–157 (printed pp.125–131), §5.3–5.4.3 and Table 5.2. Version notice at PDF p.141 identifies DOI [10.1093/erae/jbab057](https://doi.org/10.1093/erae/jbab057). | Contextual features grounded in economic domains; distinguish predictors from mechanisms. | Their prior-period context construction motivates pre-treatment timing; here lag t−1 instead of multi-year historical averages. Binary farm-program identification is not transferred to the continuous provincial intervention. |
| Rehill, arXiv:2404.13356v2 | [HTML full text](https://arxiv.org/html/2404.13356v2), §4.2 controlling on observables; §5.1–5.3 presentation and heterogeneity caveats. | Separate identification assumptions from estimation/visual presentation. | OOF partial-slope dispersion is descriptive, not proof of heterogeneous causal effects. No unverified claim of cluster-robust forest inference. |
| EconML 0.16.0 official API | [econml.grf.CausalForest](https://www.pywhy.org/EconML/_autosummary/econml.grf.CausalForest.html), local moment equation, `honest`, `inference`, `fit_intercept`, `min_var_fraction_leaf`. Installed package version matches. | Existing continuous-treatment local linear moments and honest forest. | Manual grouped nuisance residualization; inference disabled because row honesty is not province-cluster inference. Controls/moderators share X in this baseline. |

The outcome/treatment union, forced calendar/region controls, five prespecified
moderators, transformations, alpha grid, nested group splits and EN handoff rule
are explicitly engineering/design decisions. They are not a new theoretical
method and are not attributed as a theorem to these papers.

## Project documents

The archived proposal's §I asks about state investment share and next-year real
GRDP growth. §III.A proposes pre-treatment development, historical growth,
structure, population, labor and fiscal/investment background while explicitly
stating these are not confirmed confounders. Its old multi-outcome/sector and
personnel plans are superseded by the current user task. Definitions of CT0375,
CT0376, CT0054 and CT0064 were verified against the copied indicator catalog and
the original build script. The precise share intervention and choice of official
growth index require substantive sign-off; neither is silently declared official
project approval.

## Mechanism evidence status

The source dictionary supports variable meanings/units. The analyst's individual
economic mechanisms are marked PLAUSIBLE, not source-verified Vietnam causal
facts. Unexplained selected variables have blank mechanism fields. No paper is
used as blanket evidence for every DAG edge.
