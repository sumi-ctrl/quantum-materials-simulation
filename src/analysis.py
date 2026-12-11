"""Portable analysis of saved CRYSTAL results; no quantum calculations launched."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

ROOT = Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT/"data"/name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))
def numbers(data,key): return np.array([float(r[key]) for r in data])
def save(fig,name):
    (ROOT/"figures").mkdir(exist_ok=True)
    fig.savefig(ROOT/"figures"/name,dpi=180,bbox_inches="tight")
    return fig

def convergence():
    data=rows("mgo_scf_cycles.csv")
    fig,ax=plt.subplots(figsize=(7,4))
    for run in dict.fromkeys(r["run"] for r in data):
        part=[r for r in data if r["run"]==run and int(r["cycle"])>0]
        ax.semilogy(numbers(part,"cycle"),np.abs(numbers(part,"DETOT_hartree")),"o-",label=run)
    ax.set(xlabel="SCF cycle",ylabel="Absolute energy change / hartree",title="MgO: numerical SCF convergence")
    ax.legend(fontsize=8);ax.grid(alpha=.2);fig.tight_layout()
    return save(fig,"mgo_scf_convergence.png")

def functionals():
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,file,title in zip(axes,["mgo_functionals.csv","si_functionals.csv"],["MgO","Si"]):
        data=rows(file);x=np.arange(len(data))
        ax.bar(x,numbers(data,"signed_deviation_percent"),color="#287c8e")
        ax.set_xticks(x,[r["method"] for r in data],rotation=45,ha="right")
        ax.axhline(0,color="black",lw=.7);ax.set(title=title,ylabel="Lattice-parameter deviation / %")
    fig.suptitle("Accuracy depends on the property and reference");fig.tight_layout()
    return save(fig,"functional_lattice_comparison.png")

def graphene():
    bands=rows("graphene_bands.csv");dos=rows("graphene_dos.csv");knots=rows("graphene_path.csv")
    fig,axes=plt.subplots(1,2,figsize=(10,4),gridspec_kw={"width_ratios":[2,1]})
    for b in sorted(set(int(r["band"]) for r in bands)):
        part=[r for r in bands if int(r["band"])==b]
        axes[0].plot(numbers(part,"path_distance_inverse_angstrom"),numbers(part,"energy_minus_own_EF_eV"),lw=1.1)
    axes[0].set_xticks(numbers(knots,"path_distance_inverse_angstrom"),[r["label"] for r in knots])
    axes[0].set(xlabel="Reciprocal-space path",ylabel="Energy relative to model Fermi level / eV")
    axes[1].plot(numbers(dos,"total_states_per_eV"),numbers(dos,"energy_minus_own_EF_eV"),color="#287c8e")
    axes[1].set(xlabel="DOS / states eV⁻¹",ylabel="Energy relative to model Fermi level / eV")
    for ax in axes: ax.axhline(0,color="black",lw=.7,ls="--");ax.set_ylim(-20,20)
    fig.suptitle("Graphene: B3LYP, explicit carbon basis; tiny sampled gap unresolved physically")
    fig.tight_layout();return save(fig,"graphene_bands_dos.png")

def density():
    data=rows("graphene_density.csv");x=np.unique(numbers(data,"x_angstrom"));y=np.unique(numbers(data,"y_angstrom"))
    z=np.full((len(y),len(x)),np.nan)
    for r in data: z[np.searchsorted(y,float(r["y_angstrom"])),np.searchsorted(x,float(r["x_angstrom"]))]=float(r["density_electrons_per_bohr3"])
    assert np.isfinite(z).all() and np.all(z>0)
    fig,ax=plt.subplots(figsize=(6,5))
    mesh=ax.pcolormesh(x,y,z,shading="auto",norm=LogNorm(vmin=z.min(),vmax=z.max()),cmap="magma")
    ax.set(xlabel="x / Å",ylabel="y / Å",title="Graphene: total electron density in the atomic plane",aspect="equal")
    fig.colorbar(mesh,ax=ax,label="Electron density / electrons bohr⁻³ (log scale)")
    fig.tight_layout();return save(fig,"graphene_density.png")

def diagnostics():
    scf=rows("mgo_scf_summary.csv");dos=rows("graphene_dos.csv")
    x=numbers(dos,"energy_minus_own_EF_eV");y=numbers(dos,"total_states_per_eV")
    integrate=np.trapezoid if hasattr(np,"trapezoid") else np.trapz
    area=float(integrate(y,x));span=float(np.ptp(numbers(scf,"final_energy_hartree")))
    assert len(scf)==4 and span<1e-8
    assert np.all(np.diff(x)>0) and 11<area<12.1
    g=next(r for r in rows("material_summary.csv") if r["material"]=="Graphene")
    return {"MgO final-energy span / hartree":span,"Graphene selected-band DOS integral / states":area,
            "Graphene selected-band expected states":12,"Graphene DOS residual / %":100*(area-12)/12,
            "Graphene sampled separation / eV":float(g["sampled_gap_eV"]),"DOS grid step / eV":float(np.median(np.diff(x)))}

def main():
    for function in (convergence,functionals,graphene,density): plt.close(function())
    for key,value in diagnostics().items(): print(f"{key}: {value:.8g}")
if __name__=="__main__": main()
