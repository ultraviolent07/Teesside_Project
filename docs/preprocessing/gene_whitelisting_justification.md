# Gene Whitelisting Rationale & Literature Justification
## Project: Zman-seq Continuous Trajectory Inference (End-to-End VAE + Neural ODE)

> **Scope note**  
> This records the original rationale for the 51-gene whitelist and describes the historical 3,051-gene panel. The current 1,051-gene panel refits 1,000 HVGs on training myeloid cells and appends the same 51 genes. Check gene-specific biological statements against the paper before using them as publication claims. See [PREPROCESSING_1051.md](PREPROCESSING_1051.md) for the current dataset construction.

**Reference Paper:** Kirschenbaum et al., *Time-resolved single-cell transcriptomics defines immune trajectories in glioblastoma*, **Cell**, 187(1):149–165, January 4, 2024.

---

## 1. Methodology & Overview

To model immune cell trajectories in glioblastoma using deep neural networks, unsupervised Highly Variable Gene (HVG) selection was initially applied to identify the top 3,000 variable genes across 12,705 cells (12H, 24H, 36H, 48H under IgG control and anti-TREM2 antibody treatment).

While unsupervised feature selection captures high-variance global programs, genes with restricted cell-type specificity (such as the target receptor `Trem2`, which is expressed predominantly in mature tumor-associated macrophages) or low baseline expression levels can be excluded by standard variance-to-mean dispersion thresholds across pooled heterogeneous cell types.

In accordance with single-cell transcriptomics standards (*Nature Methods*, *Cell Systems*), we implemented **Feature Selection with Prior Knowledge Whitelisting**:
* **Base Features:** 3,000 Highly Variable Genes (HVGs) selected via standard Seurat dispersion.
* **Whitelisted Features:** 51 biologically critical genes directly identified in Kirschenbaum et al. (2024) as functional drivers, therapeutic targets, or hallmark markers of the monocyte-to-macrophage trajectory and anti-TREM2 perturbation response.
* **Resulting Dataset:** `zman_log1p_normalized_3051HVG_plus_whitelist.h5ad` (12,705 cells × 3,051 genes).

---

## 2. Complete Whitelist Inventory (51 Genes)

### Category A: aTREM2 Perturbation Signature (14 Genes)
*These genes are significantly induced following anti-TREM2 antibody blockade, marking the shift from immunosuppression to inflammatory anti-tumor signaling.*

| Gene Symbol | Biological Function & Role | Paper Citation & Context |
|---|---|---|
| **Trem2** | Primary therapeutic receptor target; myeloid checkpoint receptor driving TAM immunosuppressive differentiation | Page 11–13; Fig 2B, Fig 4E, Fig 5 |
| **Acp5** | Acid phosphatase 5; definitive marker defining the reprogrammed inflammatory TAM subset (termed *Acp5⁺ TAMs*) | Page 12–13; Fig 5A, Fig 5B, Fig 5C |
| **C3** | Complement component C3; key ligand predicted to drive downstream multi-cellular immune crosstalk upon TREM2 blockade (p = 3.9 × 10⁻¹⁰²) | Page 12–13; Fig 5A, Fig 5F |
| **Ccl5** | Chemokine CCL5; highly upregulated in TAMs upon aTREM2, recruits anti-tumor leukocytes (clinical significance p = 0.016) | Page 12–13; Fig 5A, Fig 5C, Fig 5F |
| **Nos2** | Inducible nitric oxide synthase (iNOS); hallmark of inflammatory / classical M1-like macrophage activation | Page 12; Fig 5A |
| **Pirb** | Paired immunoglobulin-like receptor B; inhibitory checkpoint receptor modulating macrophage activation thresholds | Page 12; Fig 5A, Fig 5C |
| **Cd72** | Surface activation marker elevated on inflammatory TAMs upon TREM2 inhibition | Page 12–13; Fig 5A, Fig 5C |
| **Cd83** | Mature antigen-presenting cell activation marker induced by aTREM2 | Page 12; Fig 5A, Fig 5C |
| **Cd63** | Tetraspanin / exosome organizer indicating myeloid activation and vesicle trafficking | Page 12; Fig 5A, Fig 5C |
| **Ifit2** | Interferon-induced protein with tetratricopeptide repeats 2; antiviral/inflammatory mediator | Page 12; Fig 5A, Fig 5C |
| **Ifit3b** | Interferon-induced effector responding to inflammatory myeloid redirection | Page 12; Fig 5A |
| **Sat1** | Spermidine/spermine N1-acetyltransferase 1; metabolic remodeling marker verified in in vitro BMDM assays | Page 12–13; Fig 5A, Fig 5C, Fig 5E |
| **Irf7** | Interferon regulatory factor 7; transcriptional driver of type I IFN-stimulated gene programs | Page 12; Fig 5A |
| **Cx3cr1** | Fractalkine receptor; regulates monocyte chemotaxis and tissue surveillance | Page 12; Fig 5A |

---

### Category B: Immunosuppressive TAM Hallmarks & IgG-Enriched Genes (19 Genes)
*These genes represent the natural tumor-protective program in control IgG conditions that is successfully suppressed upon anti-TREM2 treatment.*

| Gene Symbol | Biological Function & Role | Paper Citation & Context |
|---|---|---|
| **Cd274 (PD-L1)** | Programmed death-ligand 1; pivotal checkpoint ligand protecting tumor cells from cytotoxic T/NK attack | Page 11–13; Fig 5A, Fig 5C |
| **Il18bp** | Interleukin-18 binding protein; high-affinity decoy receptor that neutralizes pro-inflammatory IL-18 | Page 11–13; Fig 5A, Fig 5C |
| **Vegfa** | Vascular endothelial growth factor A; master pro-angiogenic driver secreted by tumor-associated macrophages | Page 12; Fig 5A, Fig 5C |
| **Flt1 (VEGFR1)** | VEGF receptor 1; drives macrophage migration toward hypoxic tumor niches | Page 12; Fig 5A, Fig 5C |
| **Pgk1** | Phosphoglycerate kinase 1; glycolytic enzyme facilitating TAM survival in hypoxic microenvironments | Page 12; Fig 5A, Fig 5C |
| **Hif1a** | Hypoxia-inducible factor 1-alpha; master TF orchestrating hypoxic metabolic suppression in mature TAMs | Page 11–13; Fig 4E, Fig 5A, Fig 5D |
| **Pdcd1lg2 (PD-L2)** | Programmed cell death 1 ligand 2; secondary inhibitory ligand elevated in suppressive TAMs | Page 12; Fig 5A |
| **Adam8** | Disintegrin and metalloproteinase domain-containing protein 8; facilitates extracellular matrix remodeling and invasion | Page 12; Fig 5A, Fig 5C |
| **Tgfbr1** | Transforming growth factor-beta receptor type 1; transduces master immunosuppressive signals | Page 10–12; Fig 4F, Fig 5A, Fig 5C |
| **Tlr7** | Toll-like receptor 7; pattern recognition receptor on myeloid cells | Page 12; Fig 5A, Fig 5C |
| **Vim** | Vimentin; mesenchymal structural intermediate filament elevated in immunosuppressive TAMs | Page 12; Fig 5C |
| **Msr1 (CD204)** | Macrophage scavenger receptor 1; mediates lipid and modified LDL uptake in tumor macrophages | Page 12; Fig 5C |
| **Dpep2** | Dipeptidase 2; highly enriched in baseline IgG TAM populations | Page 12; Fig 5C |
| **C5ar1** | Complement C5a receptor 1; anaphylatoxin receptor promoting myeloid recruitment and suppressive signaling | Page 12; Fig 5C |
| **Pkm** | Pyruvate kinase M; key regulator of the Warburg metabolic switch in tumor-infiltrating macrophages | Page 12; Fig 5C |
| **S100a11** | S100 calcium-binding protein A11; marker of immunosuppressive macrophage polarization | Page 12; Fig 5C |
| **Tagln2** | Transgelin 2; actin-binding protein enriched in control IgG TAM subsets | Page 12; Fig 5C |
| **Ifi44** | Interferon-induced protein 44; enriched in IgG control TAM baseline states | Page 12; Fig 5C |
| **Clec4n** | C-type lectin domain family 4 member N; regulatory myeloid surface receptor | Page 12; Fig 5C |

---

### Category C: Temporal Monocyte-to-TAM Trajectory & Regulatory TFs (14 Genes)
*These genes track the physical timeline of monocyte infiltration (< 12H) through intermediate differentiation to terminal regulatory macrophages (36H–48H).*

| Gene Symbol | Biological Function & Role | Paper Citation & Context |
|---|---|---|
| **Il1b** | Interleukin-1 beta; inflammatory cytokine high in early monocytes, actively downregulated in TAMs | Page 9, 11; Fig 4 |
| **Junb** | AP-1 transcription factor component active in early infiltrating monocytes | Page 9, 11; Fig 4 |
| **Fos** | AP-1 immediate early gene; transiently expressed upon tumor entry, extinguished in mature TAMs | Page 12; Fig 5D |
| **Dusp1** | Dual specificity phosphatase 1; early stress-response regulator in infiltrating monocytes | Page 12; Fig 5D |
| **Trib1** | Tribbles pseudokinase 1; essential regulator controlling monocyte differentiation into tissue macrophages | Page 9; Fig 4 |
| **Zfp36** | Tristetraprolin; mRNA-destabilizing protein regulating inflammatory turnover in early monocytes | Page 9; Fig 4 |
| **Nfkb1 (p50)** | NF-kappaB p50 subunit; master pro-inflammatory TF active in early monocyte stages | Page 11, 13; Fig 4E, Fig 5D |
| **Rela (p65)** | NF-kappaB p65 subunit; works with p50 early, downregulated during immunosuppressive TAM development | Page 11, 13; Fig 4E, Fig 5D |
| **Stat2** | Signal transducer and activator of transcription 2; active at monocyte-macrophage transition | Page 11, 13; Fig 4E, Fig 5D |
| **Irf9** | Interferon regulatory factor 9; key component of ISGF3 complex active in early antiviral responses | Page 11, 13; Fig 4E, Fig 5D |
| **Stat3** | STAT3; key immunosuppressive transcription factor monotonically upregulated in terminal TAM program | Page 11, 13; Fig 4E, Fig 5D |
| **Creb1** | CAMP-responsive element-binding protein 1; continuously upregulated across time driving suppressive TAMs | Page 11; Fig 4E |
| **Nfe2l2 (NRF2)** | Nuclear factor erythroid 2-related factor 2; terminal TAM TF suppressing inflammatory cytokine release | Page 11, 13; Fig 4E, Fig 5D |
| **Spi1 (PU.1)** | Master myeloid lineage-determining transcription factor regulating differentiation kinetics | Page 9; Fig 4 |

---

### Category D: Lymphoid Cytotoxic & Microenvironment Signaling (4 Genes)
*These genes complete the lymphoid and regulatory signaling network described in the paper.*

| Gene Symbol | Biological Function & Role | Paper Citation & Context |
|---|---|---|
| **Tgfb1** | Transforming growth factor-beta 1; master upstream immunosuppressive cytokine in the tumor microenvironment | Page 10, 11; Fig 3F, Fig 4F |
| **Zeb2** | Zinc finger E-box-binding homeobox 2; effector TF driving cytotoxic lymphocyte activity in early timepoints | Page 7, 8; Fig 3 |
| **Nkg7** | Natural killer granule protein 7; essential cytotoxic effector molecule | Page 7; Fig 3 |
| **Pmepa1** | Prostate transmembrane protein, androgen-induced 1; TGF-beta responsive marker in dysfunctional lymphocytes | Page 7, 8; Fig 3 |

---

## 3. Dataset Integration & Technical Verification

* **Output AnnData File:** `Dataset_and_preprocessing/zman_log1p_normalized_3051HVG_plus_whitelist.h5ad`
* **Cell Barcodes:** Exactly 12,705 cells (identical index to the 3,000 HVG dataset).
* **Feature Count:** Exactly 3,051 genes.
* **Pre-processing:** Total library size normalized to 10,000 counts per cell (`target_sum=1e4`) followed by natural log plus 1 transformation (`log1p`).
* **Storage Format:** Compressed sparse CSR matrix (`scipy.sparse.csr_matrix`) for optimal GPU memory efficiency.
