# Quantum mechanical simulation of materials

How do numerical choices affect an electronic-structure calculation, and what can its results tell us about bonding? This completed CRYSTAL23 study explores both questions through MgO, silicon, beryllium, urea and graphene. The portable Python notebook reproduces selected analyses from the saved laboratory results.

![Band structures across five materials](figures/five_material_band_structures.png)

## Explore the project

- [Scientific portfolio notebook](notebooks/materials_analysis.ipynb): executed narrative covering the investigation's main experiments, theory and numerical limitations, with clickable section navigation.
- [Selected numerical results](data/): CSV data with units in column names.
- [Analysis functions](src/analysis.py): reproduce the figures and numerical diagnostics.
- [Provenance](data/provenance.json): original relative source names, hashes, selected columns and a corrected MgO basis label.

## What was investigated?

| Investigation | Scientific result |
|---|---|
| MgO SCF convergence and Mulliken populations | Tightening the threshold barely changed the final energy; atomic populations, net charges and oxidation states have different meanings. |
| MgO/Si basis sets and computing cost | More contracted orbitals or SCF cycles did not directly predict runtime; lower HF energy did not guarantee a better lattice parameter. |
| Geometry and HF/DFT comparisons | Symmetry controlled which variables could relax. Lattice constants, orbital gaps and optimisation cost responded differently to method choice. |
| MgO cell scaling and structural alternatives | Energy per formula unit was nearly unchanged for equivalent cells. Denser CsCl-type packing was higher in energy than rock salt in the tested model. |
| Bands across all five materials | The calculations distinguish insulating, indirect-gap, metallic, molecular and near-contact behaviour, within different model assumptions. |
| Atom/orbital-projected DOS | O-dominated MgO valence states, equivalent Si/Be sites and Be basal/axial orbital contributions connect the bands to bonding. |
| Isolated and crystalline urea | Fixed-cell atomic relaxation changed bonds and fractional positions. Different environments and symmetry constraints prevent isolating packing alone. |
| Urea DOS sampling | A finer energy grid alone did not fix the state-count residual; reciprocal-mesh and polynomial sensitivity changed the interpretation. |
| Total electron-density slices | Ionic, shared interatomic, metallic interstitial and molecular patterns complement the reciprocal-space evidence, with slice-geometry limitations. |
| Graphene's tiny sampled separation | Printed eigenvalue precision, total-energy convergence and a physically resolved band gap are separate questions. |

## Run locally

Python 3.10 or later. From the repository folder, create and activate a virtual environment, then install the requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.analysis
python -m src.comparative
jupyter lab notebooks/materials_analysis.ipynb
```

The analysis reads only the supplied CSV files. It does not launch quantum calculations or require a CRYSTAL licence. Recalculating the original quantum models requires separately obtained CRYSTAL software and inputs.

## Reading the results

The notebook keeps numerical convergence separate from physical accuracy. It states the energy zeros, state-count conventions, structural constraints and reference values used in each comparison, and retains numerical residuals and qualified convergence results. Cross-material plots use different models and paths; they support a bonding comparison rather than a controlled ranking of material properties.

![Basis energy and cost comparison](figures/basis_energy_cost.png)

![Structure, gap and cost sensitivity](figures/functional_structure_gap_cost.png)

## Context and attribution

This portfolio is derived from taught chemistry coursework using course-supplied models and guided, AI-assisted coding and interpretation support. It was assembled after submission to present the scientific investigation and reproducible saved-data analysis. The notebook summarises the main experiments rather than reproducing every diagnostic or the assessment's question-and-answer format. Course question sheets, original teaching notebooks, textbooks, licensed executables, wavefunctions, personal identifiers and the assessed report are not distributed here. No licence is asserted over third-party course materials.

## Background reading

- R. Hoffmann, *How Chemistry and Physics Meet in the Solid State*, Angew. Chem. Int. Ed. Engl. **1987**, 26, 846–878. [DOI](https://doi.org/10.1002/anie.198708461).
- [CRYSTAL23 user manual](https://www.crystal.unito.it/include/manuals/crystal23.pdf), for SCF, optimisation and electronic-property definitions.
- A. R. West, *Solid State Chemistry and its Applications*, 2nd ed., Wiley, 2022, Tables 1.8–1.9 and 3.18. The lattice-deviation plots use the tabulated references of 4.213 Å for MgO and 5.4307 Å for Si; the printed precision limits interpretation of very small deviations.
- J. P. Perdew et al., *Understanding band gaps of solids in generalized Kohn–Sham theory*, PNAS **2017**, 114, 2801–2806. [DOI](https://doi.org/10.1073/pnas.1621352114).
- [Basis Set Exchange STO notes](https://www.basissetexchange.org/family_notes/sto/) and [NIST experimental urea geometry](https://cccbdb.nist.gov/exp2x.asp?casno=57136&charge=0); the notebook identifies the original urea structure paper and the limits of that reference.

The references provide background and program definitions; the numerical results in this repository come from the laboratory calculations documented in the provenance file.
