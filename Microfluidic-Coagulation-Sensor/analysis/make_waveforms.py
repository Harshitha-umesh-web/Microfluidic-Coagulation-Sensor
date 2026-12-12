import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from pathlib import Path
root=Path(__file__).resolve().parent
P=pd.read_csv(root/'data/plateau_estimates.csv'); D=pd.read_csv(root/'data/digitized_waveforms.csv')
C=np.array([[.13411411,-.07421332],[-.07421332,.10937761]])*1e-12+50e-12*np.eye(2); G=np.eye(2)/1e10
Ci=np.linalg.inv(C); t=np.arange(0,100.001,.05)
fig,axs=plt.subplots(1,2,figsize=(10,3.3),layout='constrained')
for ax,(assay,p,t0,tau) in zip(axs,[('APTT',80,[29.728,35.112],[4.266,2.021]),('PT',40,[13.016,16.401],[3.760,2.882])]):
    plateau=[]
    for ch in (1,2):
        y=-P[(P.assay==assay)&(P.channel==ch)].groupby('plasma_percent').plateau_mV.mean().sort_index(); lo,hi=y.index[[0,-1]]/100; a0,a1=y.iloc[[0,-1]]; b=(a1-a0)/(a0/lo-a1/hi); a=a0*(b+lo)/lo; plateau.append(a*(p/100)/(b+p/100))
    print(assay,p,plateau)
    I0=-np.array(plateau)*1e-3/1e10; t0=np.array(t0);tau=np.array(tau)
    v=solve_ivp(lambda x,v:Ci@(I0*(1-np.exp(-np.maximum(x-t0,0)/tau))-G@v),(0,100),[0,0],t_eval=t,method='Radau',rtol=1e-8,atol=1e-11).y*1e3
    for i,color in enumerate(['#1769a7','#d66b19']):
        rows=D[(D.assay==assay)&(D.plasma_percent==p)&(D.channel==i+1)]
        ax.scatter(rows.scan_time_s,rows.voltage_mV,s=4,color=color,alpha=.22,label=f'CH{i+1} digitized')
        ax.plot(t,v[i],color=color,lw=1.6,label=f'CH{i+1} model')
    ax.set(xlabel='Scan time (s)',ylabel='Voltage (mV)',title=f'{assay}: {p}% plasma',xlim=(0,100)); ax.grid(alpha=.22); ax.legend(fontsize=8,loc='best')
fig.savefig(root/'figures/07_selected_waveforms.png',dpi=240)
