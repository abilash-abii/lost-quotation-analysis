"""Synthetic reconstruction of the Lost Quotation Analysis dashboard (ERPNext Insights
style) — fake data, no company information. Mirrors the real layout for portfolio use."""
import numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.gridspec as gridspec
np.random.seed(20)

C_PRIMARY="#4361ee"; C_TEAL="#4cc9f0"; C_PURPLE="#7209b7"; C_AMBER="#f8961e"
C_RED="#e63946"; C_GREEN="#2a9d8f"; C_PINK="#ef476f"; C_NAVY="#1d2d5c"
INK="#1d2433"; MUTED="#6b7280"; CARD="#ffffff"; BG="#f4f6fb"

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#e5e7eb",
    "axes.linewidth":0.8,"text.color":INK,"axes.labelcolor":INK,"xtick.color":MUTED,"ytick.color":MUTED})

fig=plt.figure(figsize=(16,11),dpi=125); fig.patch.set_facecolor(BG)
gs=gridspec.GridSpec(4,6,figure=fig,height_ratios=[0.5,0.8,1.15,1.15],hspace=0.62,wspace=0.6,
    left=0.03,right=0.97,top=0.95,bottom=0.06)

def card(ax,title,value,sub,accent):
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.02,0.08),0.96,0.84,boxstyle="round,pad=0.02,rounding_size=0.06",lw=0,fc=CARD,mutation_aspect=0.5))
    ax.add_patch(FancyBboxPatch((0.02,0.08),0.05,0.84,boxstyle="round,pad=0,rounding_size=0.02",lw=0,fc=accent))
    ax.text(0.12,0.64,value,fontsize=18,fontweight="bold",va="center",color=INK)
    ax.text(0.12,0.35,title,fontsize=10,va="center",color=INK,fontweight="600")
    ax.text(0.12,0.19,sub,fontsize=8.4,va="center",color=MUTED); ax.set_xlim(0,1); ax.set_ylim(0,1)

# Header
hax=fig.add_subplot(gs[0,:]); hax.axis("off")
hax.text(0,0.6,"Lost Quotation Analysis — FY 2026-27",fontsize=19,fontweight="bold",color=INK,va="center")
hax.text(0,0.12,"B2B / OEM Manufacturing  ·  5 Branches  ·  ERPNext Insights  (synthetic sample — no company data)",
    fontsize=10,color=MUTED,va="center")
hax.text(1,0.5,"Abilash K S",fontsize=11,color=C_PRIMARY,fontweight="bold",ha="right",va="center")
hax.set_xlim(0,1); hax.set_ylim(0,1)

kpis=[("Total Quotation","4,662","all quotes raised",C_PRIMARY),
      ("Ordered","2,853","converted to orders",C_GREEN),
      ("Open Pipeline","610","live, undecided",C_AMBER),
      ("Lost Quotation","1,113","lost deals",C_RED),
      ("Win Rate","84.3%","▲ 24% vs prior",C_GREEN),
      ("Lost Rate","15.7%","▼ 51% vs prior",C_TEAL)]
for i,(t,v,s,a) in enumerate(kpis): card(fig.add_subplot(gs[1,i]),t,v,s,a)

# Product-wise loss (donut)
ax1=fig.add_subplot(gs[2,0:2])
prod=["Weld Mesh","Perforated Sheet","Wire Mesh","Chain link/Barbed","Wire Screen","Sheet","Expanded Metal","Others"]
pv=[43,18,12,11,10,2,2,2]
cols=[C_PRIMARY,C_PINK,C_GREEN,C_RED,C_AMBER,C_NAVY,C_TEAL,"#cbd5e1"]
w,_=ax1.pie(pv,colors=cols,startangle=90,counterclock=False,wedgeprops=dict(width=0.42,edgecolor="white"))
ax1.legend(w,[f"{p} ({v}%)" for p,v in zip(prod,pv)],loc="center left",bbox_to_anchor=(0.92,0.5),fontsize=7.6,frameon=False)
ax1.set_title("Product-wise Lost Share",fontsize=12,fontweight="bold",loc="left",pad=8)

# Lost reasons by value (bar)
ax2=fig.add_subplot(gs[2,2:4])
reasons=["Commercial","Competition","Delivery","Product","Internal","No Decision","Price"]
vals=[0.26,0.35,0.59,2.0,4.1,5.0,6.7]  # Cr
b=ax2.barh(reasons,vals,color=[ "#cbd5e1","#cbd5e1","#cbd5e1",C_TEAL,C_PURPLE,C_AMBER,C_RED])
for bar,v in zip(b,vals): ax2.text(v+0.1,bar.get_y()+bar.get_height()/2,f"₹{v:.1f}Cr" if v>=1 else f"₹{v*100:.0f}L",va="center",fontsize=8.5,color=INK,fontweight="600")
ax2.set_title("Lost Reasons by Value",fontsize=12,fontweight="bold",loc="left",pad=8)
ax2.set_xlim(0,7.8); ax2.spines[["top","right"]].set_visible(False); ax2.set_facecolor(CARD); ax2.tick_params(length=0)

# Total vs Won vs Lost (monthly)
ax3=fig.add_subplot(gs[2,4:6])
months=["Apr","May","Jun"]; won=[6.4,6.1,4.2]; lost=[7.9,9.2,1.7]; total=[16.2,19.8,13.0]
x=np.arange(3)
ax3.bar(x,won,0.5,label="Won",color=C_NAVY)
ax3.bar(x,lost,0.5,bottom=won,label="Lost",color=C_AMBER)
for i in range(3):
    ax3.text(i,won[i]/2,f"{won[i]}",ha="center",va="center",color="white",fontsize=8.5,fontweight="600")
    ax3.text(i,won[i]+lost[i]/2,f"{lost[i]}",ha="center",va="center",color="white",fontsize=8.5,fontweight="600")
ax3.plot(x,total,color=C_GREEN,lw=2,marker="o",ms=5,label="Total Qo")
for i in range(3): ax3.text(i,total[i]+0.6,f"{total[i]}Cr",ha="center",fontsize=8.3,color=C_GREEN,fontweight="600")
ax3.set_title("Total vs Won vs Lost (₹ Cr)",fontsize=12,fontweight="bold",loc="left",pad=8)
ax3.set_xticks(x); ax3.set_xticklabels(months); ax3.set_ylim(0,23)
ax3.legend(frameon=False,fontsize=7.5,ncol=3,loc="upper center"); ax3.spines[["top","right"]].set_visible(False)
ax3.set_facecolor(CARD); ax3.tick_params(length=0)

# Branch-wise lost value (bar, stands in for Sankey)
ax4=fig.add_subplot(gs[3,0:3])
branches=["Chennai","Ahmedabad","Coimbatore","Hyderabad","Mumbai"]
bv=[1.9,2.3,4.8,3.1,6.6]
b4=ax4.barh(branches,bv,color=C_PRIMARY,height=0.6)
for bar,v in zip(b4,bv): ax4.text(v+0.1,bar.get_y()+bar.get_height()/2,f"₹{v:.1f}Cr",va="center",fontsize=8.6,color=INK,fontweight="600")
ax4.set_title("Lost Value by Branch  (flows into Price / No-Decision / Internal in live Sankey)",fontsize=11.5,fontweight="bold",loc="left",pad=8)
ax4.set_xlim(0,7.6); ax4.spines[["top","right"]].set_visible(False); ax4.set_facecolor(CARD); ax4.tick_params(length=0)

# Risk flag categories
ax5=fig.add_subplot(gs[3,3:6])
flags=["One-Time","Starting to Repeat","Repeated Loss"]; fv=[1561,220,91]
b5=ax5.bar(flags,fv,color=[C_GREEN,C_AMBER,C_RED],width=0.55)
for bar,v in zip(b5,fv): ax5.text(bar.get_x()+bar.get_width()/2,v+25,f"{v:,}",ha="center",fontsize=10,fontweight="bold",color=INK)
ax5.set_title("Risk Flag — Item Wise (repeat-loss targeting)",fontsize=11.5,fontweight="bold",loc="left",pad=8)
ax5.set_ylim(0,1750); ax5.spines[["top","right"]].set_visible(False); ax5.set_facecolor(CARD); ax5.tick_params(length=0)

plt.savefig("assets/lost_quotation_dashboard.png",facecolor=BG,bbox_inches="tight",dpi=125)
print("saved lost_quotation_dashboard.png")
