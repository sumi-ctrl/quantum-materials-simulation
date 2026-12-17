"""Comparative scientific figures from curated, saved CRYSTAL23 numerical results."""
import numpy as np
from .analysis import rows, numbers, save
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

COLORS={"HF":"#2166ac","B3LYP":"#b35806"}


def basis_comparison():
    fig,axes=plt.subplots(2,2,figsize=(11,7))
    for row,file,title,ecol in [(0,"mgo_basis.csv","MgO","energy_run1_hartree"),
                                (1,"si_basis.csv","Si","energy_run1_per_cell_hartree")]:
        data=rows(file);labels=[r["basis"] for r in data];x=np.arange(len(data))
        baseline=next(float(r[ecol]) for r in data if r["basis"]=="STO-3G")
        axes[row,0].bar(x,numbers(data,ecol)-baseline,color="#287c8e")
        axes[row,0].set(ylabel="E − E(STO-3G) / hartree",title=title+": fixed-geometry HF energy")
        median=numbers(data,"median_wall_time_s")
        error=np.array([median-numbers(data,"min_wall_time_s"),numbers(data,"max_wall_time_s")-median])
        axes[row,1].bar(x,median,yerr=error,capsize=4,color="#bb683b")
        axes[row,1].set(yscale="log",ylabel="Elapsed time / s (log scale)",title=title+": three runs per basis")
        axes[row,1].set_ylim(median.min()*.8,median.max()*1.8)
        for ax in axes[row]:ax.set_xticks(x,labels)
        for j,r in enumerate(data):axes[row,1].annotate(r["number_of_AOs"]+" AOs",(j,median[j]),xytext=(0,8),textcoords="offset points",ha="center",fontsize=8)
    axes[0,0].set_ylabel("Energy change / hartree per MgO")
    axes[1,0].set_ylabel("Energy change / hartree per two-Si cell")
    fig.tight_layout();return save(fig,"basis_energy_cost.png")


def geometry():
    m=rows("mgo_geometry.csv");b=rows("be_geometry.csv")
    fig,axes=plt.subplots(1,3,figsize=(12,3.8))
    x=numbers(m,"geometry_point")
    axes[0].plot(x,numbers(m,"a_conventional_angstrom"),"o-")
    axes[0].axhline(4.213,color="#2b8c5a",ls="--",label="West reference")
    axes[0].set(title="MgO: one cell scale",xlabel="Geometry evaluation",ylabel="Conventional a / Å")
    axes[0].legend(fontsize=8)
    axes[0].set_xticks(x)
    axes[1].semilogy(x,numbers(m,"max_gradient"),"o-")
    axes[1].axhline(float(m[-1]["max_gradient_threshold"]),color="black",ls=":",label="Max-gradient limit")
    axes[1].set(title="MgO: refreshed final check",xlabel="Geometry evaluation",ylabel="Maximum gradient / a.u.")
    axes[1].scatter([x[-1]],[float(m[-1]["max_gradient"])],color="#b35806",s=65,zorder=4,label="FINALRUN")
    axes[1].legend(fontsize=8)
    axes[1].set_xticks(x)
    for col,label in [("a_angstrom","a (= b)"),("c_angstrom","c")]:
        y=numbers(b,col);axes[2].plot(numbers(b,"point"),100*(y/y[0]-1),"o-",label=label)
    axes[2].set(title="Be: two independent lengths",xlabel="Geometry evaluation",ylabel="Change from starting length / %")
    axes[2].legend(fontsize=8)
    fig.tight_layout();return save(fig,"geometry_and_symmetry.png")


def functional_comparison():
    fig,axes=plt.subplots(2,3,figsize=(12,7))
    for i,file,title,gap in [(0,"mgo_functionals.csv","MgO","final_reported_gap_eV"),
                             (1,"si_functionals.csv","Si","final_reported_mesh_gap_eV")]:
        data=rows(file);x=np.arange(len(data));labels=[r["method"] for r in data]
        for ax,col,ylab,color in zip(axes[i],["signed_deviation_percent",gap,"wall_time_seconds"],
            ["Lattice deviation / %","SCF-mesh orbital gap / eV","Optimisation time / s"],["#287c8e","#72579a","#bb683b"]):
            ax.bar(x,numbers(data,col),color=color);ax.set_xticks(x,labels,rotation=45,ha="right")
            ax.set(title=title,ylabel=ylab)
        axes[i,0].axhline(0,color="black",lw=.7)
    fig.suptitle("Structural agreement, orbital gaps and computational cost are distinct")
    fig.tight_layout();return save(fig,"functional_structure_gap_cost.png")


def size_scaling():
    data=rows("mgo_size_scaling.csv");x=np.arange(len(data))
    fig,axes=plt.subplots(1,2,figsize=(10,3.8))
    axes[0].plot(numbers(data,"MgO_units"),numbers(data,"total_energy_hartree"),"o")
    n=numbers(data,"MgO_units");axes[0].plot(n,n*float(data[0]["total_energy_hartree"]),ls="--",color="gray",label="N × primitive energy")
    axes[0].set(xlabel="MgO formula units in cell",ylabel="Total energy / hartree",title="Extensive total energy")
    axes[0].legend(fontsize=8)
    axes[1].bar(x,1e6*numbers(data,"per_MgO_residual_hartree"),color="#287c8e")
    axes[1].set_xticks(x,[r["representation"] for r in data],rotation=15,ha="right")
    axes[1].set(ylabel="Per-MgO residual / μhartree",title="Nearly unchanged normalised energy")
    fig.tight_layout();return save(fig,"mgo_energy_scaling.png")


def band_comparison():
    data=rows("material_bands.csv");fig,axes=plt.subplots(2,3,figsize=(13,8))
    specs=[("MgO",["HF"],(-25,25)),("Si",["HF","B3LYP"],(-18,10)),
           ("Be",["LDA/PZ"],(-14,20)),("Urea",["HF","B3LYP"],(-30,22)),("Graphene",["B3LYP"],(-22,20))]
    for ax,(material,methods,ylim) in zip(axes.flat,specs):
        for method in methods:
            subset=[r for r in data if r["material"]==material and r["method"]==method]
            for band in sorted(set(int(r["band"]) for r in subset)):
                part=[r for r in subset if int(r["band"])==band]
                # These five selected paths are continuous. The discontinuous
                # Pm-3m path is not in this figure; retain segments in the CSV.
                ax.plot(numbers(part,"path_distance_inverse_angstrom"),numbers(part,"energy_relative_eV"),
                 color=COLORS.get(method,"#287c8e"),ls="--" if len(methods)>1 and method=="HF" else "-",lw=.8)
            ax.plot([],[],color=COLORS.get(method,"#287c8e"),ls="--" if len(methods)>1 and method=="HF" else "-",label=method)
        ax.axhline(0,color="black",lw=.6);ax.set_ylim(*ylim);ax.set_title(material)
        ax.set(xlabel="Path distance / Å⁻¹",ylabel="Relative energy / eV");ax.legend(fontsize=8)
    # Tick locations are reconstructed from selected-band segment endpoints.
    for ax,(material,methods,_) in zip(axes.flat,specs):
        if material=="Urea":continue  # Nine-segment path listed in the caption, numeric metric retained.
        selected=[r for r in data if r["material"]==material and r["method"]==methods[-1]]
        first=min(int(r["band"]) for r in selected);selected=[r for r in selected if int(r["band"])==first]
        ends=[0.0]+[max(float(r["path_distance_inverse_angstrom"]) for r in selected if r["segment"]==seg) for seg in dict.fromkeys(r["segment"] for r in selected)]
        labels={"MgO":["Γ","X","W","L","Γ"],"Si":["Γ","X","W","L","Γ"],"Be":["Γ","M","L","H","K","Γ"],"Graphene":["Γ","M","M*","K","Γ"]}[material]
        if len(ends)==len(labels):ax.set_xticks(ends,labels)
    axes.flat[-1].axis("off")
    axes.flat[-1].text(0,.92,"Each panel has its own energy zero\nand reciprocal-space path.\n\nMgO, Si, urea: sampled VBM = 0\nBe, graphene: own EF = 0\n\nCore bands omitted for readability.\nHF dashed where compared with B3LYP.\n\nUrea path (fractional reciprocal):\nΓ–(½,0,0)–(½,½,0)–Γ–(0,½,0)\n–(0,½,½)–Γ–(0,0,½)–(½,0,½)–Γ",va="top",fontsize=10,linespacing=1.5)
    fig.tight_layout();return save(fig,"five_material_band_structures.png")


def projected_dos():
    fig,axes=plt.subplots(2,2,figsize=(11,7))
    m=rows("mgo_dos.csv");s=[r for r in rows("si_dos.csv") if r["method"]=="B3LYP"];b=rows("be_dos.csv")
    for key,label in [("Mg_states_per_eV_per_MgO","Mg"),("O_states_per_eV_per_MgO","O"),("total_states_per_eV_per_MgO","Total")]:
        axes[0,0].plot(numbers(m,"energy_relative_VBM_eV"),numbers(m,key),label=label,lw=1)
    for key,label in [("Si1_states_per_eV_per_primitive_cell","Si1"),("Si2_states_per_eV_per_primitive_cell","Si2"),("total_states_per_eV_per_primitive_cell","Total")]:
        axes[0,1].plot(numbers(s,"energy_relative_VBM_eV"),numbers(s,key),label=label,ls="--" if label=="Si2" else "-",lw=1)
    for ax,job,projections in [(axes[1,0],"atoms",["Be1","Be2","total cell"]),
                                (axes[1,1],"orbitals",["s group:1,2","px+py:3,4","pz:5"])]:
        for projection in projections:
            p=[r for r in b if r["job"]==job and r["projection"]==projection]
            ax.plot(numbers(p,"energy_relative_NEWK_EF_eV"),numbers(p,"DOS_states_per_eV_per_cell"),label=projection,ls="--" if projection=="Be2" else "-",lw=1)
    for ax,title,zero in zip(axes.flat,["MgO HF: O-dominated valence weight","Si B3LYP: equivalent atom projections","Be: two equivalent sites","Be1: basal and axial orbital groups"],["VBM","VBM","EF","EF"]):
        ax.axvline(0,color="black",lw=.6,ls=":");ax.axhline(0,color="gray",lw=.4)
        ax.set(title=title,xlabel=f"Energy relative to own {zero} / eV",ylabel="DOS / states eV⁻¹ cell⁻¹")
        ax.legend(fontsize=8)
    axes[1,1].set_xlim(-4,6)
    fig.tight_layout();return save(fig,"atom_and_orbital_dos.png")


def urea_comparison():
    bonds=rows("urea_bond_changes.csv");weights=rows("urea_frontier_projections.csv")
    classes=list(dict.fromkeys(r["bond_class"] for r in bonds));x=np.arange(len(classes))
    fig,axes=plt.subplots(1,2,figsize=(12,4.5))
    for i,method in enumerate(("HF","B3LYP")):
        y=[np.mean([float(r["crystal_vs_molecule_change_percent"]) for r in bonds if r["method"]==method and r["bond_class"]==c]) for c in classes]
        axes[0].bar(x+(i-.5)*.35,y,width=.35,color=COLORS[method],label=method)
    axes[0].set_xticks(x,[s.replace(" towards ","\ntowards ").replace(" away from ","\naway from ") for s in classes])
    axes[0].axhline(0,color="black",lw=.7);axes[0].set(ylabel="(Crystal − molecule) / molecule / %",title="Urea: fixed-cell atomic relaxation")
    axes[0].legend(fontsize=8)
    bars=[("HF","16"),("HF","17"),("B3LYP","16"),("B3LYP","17")];bottom=np.zeros(4)
    for projection,label in [("C1","C"),("O2","O"),("N3 + N4","N pair"),("H5 + H6 + H7 + H8","H quartet")]:
        values=np.array([float(next(r["percent_of_printed_band_weight"] for r in weights if r["method"]==m and r["band"]==b and r["projection"]==projection)) for m,b in bars])
        axes[1].bar(np.arange(4),values,bottom=bottom,label=label);bottom+=values
    axes[1].set_xticks(np.arange(4),[m+"\n"+("occupied 16" if b=="16" else "empty 17") for m,b in bars])
    axes[1].set(ylabel="Whole-band Mulliken weight / %",title="Urea: frontier-band atom-group character")
    axes[1].legend(fontsize=8,ncol=2);axes[1].set_ylim(0,114)
    fig.tight_layout();return save(fig,"urea_geometry_and_frontier_character.png")


def sampling():
    data=rows("urea_dos_sampling.csv");fig,axes=plt.subplots(1,3,figsize=(12,4))
    for method in ("HF","B3LYP"):
        part=[r for r in data if r["method"]==method]
        configs=[([r for r in part if r["Monkhorst_factor"]=="2" and r["Legendre_polynomials"]=="12"],"requested_energy_points"),
                 ([r for r in part if r["requested_energy_points"]=="40000" and r["Legendre_polynomials"]=="12"],"Monkhorst_factor"),
                 ([r for r in part if r["requested_energy_points"]=="40000" and r["Monkhorst_factor"]=="8"],"Legendre_polynomials")]
        for ax,(part,col) in zip(axes,configs):
            part=sorted(part,key=lambda r:float(r[col]));ax.plot(numbers(part,col),np.abs(numbers(part,"full_window_residual_percent")),"o-",label=method,color=COLORS[method])
    for ax,title,xlabel in zip(axes,["K = 2, P = 12","40k energy points, P = 12","40k energy points, K = 8"],["Requested energy points","Monkhorst factor K (Gilat = 2K)","Legendre order P"]):
        ax.set(title=title,xlabel=xlabel,ylabel="Absolute 32-state count residual / %");ax.legend(fontsize=8);ax.grid(alpha=.2)
    axes[0].set_xscale("log")
    axes[0].set_xticks([2000,20000,40000],["2k","20k","40k"])
    axes[0].minorticks_off()
    axes[1].set_xticks([2,4,8]);axes[2].set_xticks([6,12,18])
    fig.tight_layout();return save(fig,"urea_dos_sampling.png")


def _density(ax,data,xcol,ycol,zcol,title,norm=None):
    x=np.unique(numbers(data,xcol));y=np.unique(numbers(data,ycol));z=np.full((len(y),len(x)),np.nan)
    for r in data:z[np.searchsorted(y,float(r[ycol])),np.searchsorted(x,float(r[xcol]))]=float(r[zcol])
    assert np.isfinite(z).all(),title
    if norm is None:norm=LogNorm(vmin=z[z>0].min(),vmax=z.max())
    mesh=ax.pcolormesh(x,y,z,shading="auto",norm=norm,cmap="magma")
    ax.set(title=title,aspect="equal")
    return mesh


def density_comparison():
    fig,axes=plt.subplots(2,2,figsize=(10,9))
    for ax,file,xcol,ycol,zcol,title in [
      (axes[0,0],"mgo_density.csv","x_angstrom","y_angstrom","electron_density_per_bohr3","MgO HF: z = 0"),
      (axes[0,1],"si_density.csv","x_angstrom","y_angstrom","electron_density_per_bohr3","Si B3LYP: z = 0; no nuclei in plane"),
      (axes[1,0],"be_density.csv","basal_distance_angstrom","z_angstrom","electron_density_per_bohr3","Be LDA/PZ: c-parallel slice"),
      (axes[1,1],"graphene_density.csv","x_angstrom","y_angstrom","density_electrons_per_bohr3","Graphene B3LYP: atomic plane")]:
        mesh=_density(ax,rows(file),xcol,ycol,zcol,title)
        ax.set(xlabel="Basal distance / Å" if "basal" in xcol else "x / Å",ylabel="z / Å" if ycol=="z_angstrom" else "y / Å")
        fig.colorbar(mesh,ax=ax,shrink=.8,label="electrons bohr⁻³ (log)")
    fig.suptitle("Total-density slices: separate colour ranges; different models and planes")
    fig.tight_layout();return save(fig,"four_material_density_slices.png")


def urea_density():
    data=rows("urea_density.csv");fig=plt.figure(figsize=(12,4.3))
    grid=fig.add_gridspec(1,3,width_ratios=[1,1,.035])
    axes=[fig.add_subplot(grid[0,i]) for i in range(2)]
    color_axis=fig.add_subplot(grid[0,2])
    for ax,method in zip(axes,("HF","B3LYP")):
        p=[r for r in data if r["method"]==method]
        mesh=_density(ax,p,"y_angstrom","z_angstrom","density_electrons_per_bohr3",method+": fixed x = 0 slice",LogNorm(vmin=1e-8,vmax=1e3))
        ax.set(xlabel="y / Å",ylabel="z / Å")
    fig.colorbar(mesh,cax=color_axis,label="electrons bohr⁻³ (shared log scale)")
    fig.suptitle("Urea: different relaxed geometries intersect the same plane differently",fontsize=12)
    fig.tight_layout(rect=(0,0,1,.94))
    return save(fig,"urea_density_geometry_limit.png")


def verify():
    """Check scientific transformations, not just the presence of output files."""
    size=rows("mgo_size_scaling.csv")
    for r in size:
        assert np.isclose(float(r["total_energy_hartree"])/float(r["MgO_units"]),float(r["energy_per_MgO_hartree"]),rtol=0,atol=1e-10)
    for r in rows("urea_bond_changes.csv"):
        actual=100*(float(r["crystal_angstrom"])-float(r["molecule_angstrom"]))/float(r["molecule_angstrom"])
        assert np.isclose(actual,float(r["crystal_vs_molecule_change_percent"]),rtol=0,atol=1e-10)
    bands=rows("material_bands.csv")
    assert set(r["material"] for r in bands)=={"MgO","Si","Be","Urea","Graphene"}
    be=[r for r in bands if r["material"]=="Be" and r["band"]=="4"]
    assert numbers(be,"energy_relative_eV").min()<0<numbers(be,"energy_relative_eV").max()
    for method in ("HF","B3LYP"):
        p=[r for r in rows("urea_dos_sampling.csv") if r["method"]==method]
        residual={r["case"]:abs(float(r["full_window_residual_percent"])) for r in p}
        assert residual["E40k_K8_P12"]<residual["E40k_K4_P12"]<residual["E40k_K2_P12"]
    return {"formula_unit_normalisation":"passed","urea_percentage_reference":"passed","five_material_coverage":"passed","Be_Fermi_crossing":"passed","urea_mesh_sensitivity":"passed"}


def main():
    for function in (basis_comparison,geometry,functional_comparison,size_scaling,band_comparison,projected_dos,urea_comparison,sampling,density_comparison,urea_density):
        plt.close(function())
    print(verify())


if __name__=="__main__":main()
