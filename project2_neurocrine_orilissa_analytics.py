import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(215)
n_pts = 24
months = np.arange(1, n_pts + 1)

BLUE="#1F4E79"; ORANGE="#E36C09"; TEAL="#00B0A8"; RED="#C00000"; LGREY="#F2F2F2"

xbar = 184.2; scale = 22
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
data_xmr[3] = 264.2; data_xmr[12] = 124.2; data_xmr[20] = 264.8
mr = np.abs(np.diff(data_xmr)); mr_bar = mr.mean(); sigma = mr_bar / 1.128
ucl_xmr = xbar + 3*sigma; lcl_xmr = xbar - 3*sigma

pbar = 0.724; n_p = 200
data_p = rng.normal(pbar, 0.018, n_pts)
data_p = np.clip(data_p, pbar - 0.04, pbar + 0.04)
data_p[4] = 0.614; data_p[13] = 0.844; data_p[21] = 0.624
sigma_p = np.sqrt(pbar*(1-pbar)/n_p)
ucl_p = pbar + 3*sigma_p; lcl_p = pbar - 3*sigma_p

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax = axes[0]
ax.set_facecolor(LGREY)
ax.plot(months, data_xmr, color=BLUE, marker='o', markersize=4, linewidth=1.4, label='Active Patients')
ax.axhline(xbar, color=TEAL, linewidth=1.2, linestyle='--', label='X-bar=184.2')
ax.axhline(ucl_xmr, color=RED, linewidth=1.0, linestyle=':', label='UCL')
ax.axhline(lcl_xmr, color=RED, linewidth=1.0, linestyle=':', label='LCL')
for idx in [3, 12, 20]:
    ax.plot(months[idx], data_xmr[idx], 'o', color=ORANGE, markersize=8, zorder=5)
ax.set_title("Orilissa Endometriosis: Active Patients/Month (XmR)", color=BLUE, fontsize=10, fontweight='bold')
ax.set_xlabel("Month", fontsize=9); ax.set_ylabel("Active Patients", fontsize=9)
ax.legend(fontsize=7); ax.grid(True, alpha=0.3)

ax2 = axes[1]
ax2.set_facecolor(LGREY)
ax2.plot(months, data_p, color=BLUE, marker='o', markersize=4, linewidth=1.4, label='Pain Response Rate')
ax2.axhline(pbar, color=TEAL, linewidth=1.2, linestyle='--', label='p-bar=72.4%')
ax2.axhline(ucl_p, color=RED, linewidth=1.0, linestyle=':', label='UCL')
ax2.axhline(lcl_p, color=RED, linewidth=1.0, linestyle=':', label='LCL')
for idx in [4, 13, 21]:
    ax2.plot(months[idx], data_p[idx], 'o', color=ORANGE, markersize=8, zorder=5)
ax2.set_title("Orilissa Endometriosis: 12-Week Dysmenorrhoea Pain Response Rate (p-chart)", color=BLUE, fontsize=9, fontweight='bold')
ax2.set_xlabel("Month", fontsize=9); ax2.set_ylabel("Pain Response Rate", fontsize=9)
ax2.legend(fontsize=7); ax2.grid(True, alpha=0.3)

plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight'); plt.close()
print("Saved: %s" % out)
