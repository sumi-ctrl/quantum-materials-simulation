# Quantum mechanical simulation of materials

Completed computational chemistry coursework using CRYSTAL23, with a portable Python analysis of selected numerical results. The study covers MgO, silicon, beryllium, urea and graphene and compares electronic structure with bonding, numerical convergence and model choice.

![Graphene band structure and DOS](figures/graphene_bands_dos.png)

## Explore the project

- [Analysis notebook](notebooks/materials_analysis.ipynb): executed, self-contained explanations and plots.
- [Selected numerical results](data/): CSV data with units in column names.
- [Analysis functions](src/analysis.py): reproduce the figures and numerical diagnostics.
- [Provenance](data/provenance.json): original relative source names, hashes, selected columns and a corrected MgO basis label.

## Run locally

Python 3.10 or later. From the repository folder, create and activate a virtual environment, then install the requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.analysis
jupyter lab notebooks/materials_analysis.ipynb
```

The analysis reads only the supplied CSV files. It does not launch quantum calculations or require a CRYSTAL licence. Recalculating the original quantum models requires separately obtained CRYSTAL software and inputs.

## Findings and limits

- MgO SCF threshold tests gave nearly identical final energies, while changing the basis had a much larger effect. Electronic convergence does not remove basis or Hartree–Fock errors.
- HF and density functionals predicted different relaxed lattice constants and gaps for MgO and Si. Accuracy is property-specific; absolute total energies from different functionals are not a stability ranking.
- Sampled bands distinguish large-gap MgO and urea, indirect-gap Si, metallic Be and near-contact graphene. Methods, bases and geometries differ across materials, so this is a descriptive comparison rather than a controlled benchmark.
- Graphene has a small positive sampled separation of approximately 8.71 × 10⁻⁵ eV. It does not establish a resolved physical band gap. Its DOS grid is much coarser, and the selected-band DOS integrates to about 11.605 states versus 12 expected states: a numerical representation residual, not electron loss.
- Electron-density slices support spatial interpretation of bonding, but cannot quantify percentage covalency or the three-dimensional electron count by a two-dimensional integral.

![Functional sensitivity](figures/functional_lattice_comparison.png)

## Context and attribution

This portfolio is derived from a taught chemistry laboratory, using course-supplied models and guided, AI-assisted coding and analysis support. It presents completed coursework and a reproducible analysis of saved results; it is not independent research or a claim of sole authorship of the original computational workflow. The portfolio code and selected data were assembled after submission. Course question sheets, original teaching notebooks, textbooks, licensed executables, wavefunctions, personal identifiers and the assessed report are not distributed here. No licence is asserted over third-party course materials.

## Background reading

- R. Hoffmann, *How Chemistry and Physics Meet in the Solid State*, Angew. Chem. Int. Ed. Engl. **1987**, 26, 846–878. [DOI](https://doi.org/10.1002/anie.198708461).
- [CRYSTAL23 user manual](https://www.crystal.unito.it/include/manuals/crystal23.pdf), for SCF, optimisation and electronic-property definitions.
- A. R. West, *Solid State Chemistry and its Applications*, 2nd ed., Wiley, 2022, Tables 1.8–1.9 and 3.18. The lattice-deviation plots use the tabulated references of 4.213 Å for MgO and 5.4307 Å for Si; the printed precision limits interpretation of very small deviations.

The references provide background and program definitions; the numerical results in this repository come from the laboratory calculations documented in the provenance file.
