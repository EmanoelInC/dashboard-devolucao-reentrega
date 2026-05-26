"""
Dashboard Devolução × Reentrega — CDDNPA (Maio 2025)
=====================================================
Autor: Emanoel Cavalcante
Fonte: Reunião de Performance Operacional CDDNPA – Maio 2025

Case real: Taxa de devolução de 10% vs SLA de 5%.
Picos identificados: 21% em 02/05 e 15% em 21/05.
Total: 123.430 tons devolvidas e 23.764 caixas em Mai/25.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

np.random.seed(2025)

BG      = '#0a0d14'
SURFACE = '#111520'
BORDER  = '#1e2740'
VERDE   = '#00d4a4'
AZUL    = '#4f7fff'
AMARELO = '#fbbf24'
VERMELHO = '#ff6b6b'
ROXO    = '#a78bfa'
TEXTO   = '#e8ecf5'
MUTED   = '#8290aa'

# ──────────────────────────────────────────────
# 1. DADOS — baseados nos valores reais
# ──────────────────────────────────────────────

dias = list(range(1, 32))

# Perfil real: picos em dia 2 (21%) e dia 21 (15%), média geral 10%
dev_pct = np.random.normal(8, 3, 31).clip(1, 30)
dev_pct[1]  = 21.0   # pico 02/05
dev_pct[20] = 15.0   # pico 21/05
dev_pct[7]  = 13.5
dev_pct[14] = 11.8

# Tons rua por dia (total mês: 1.504.690)
tons_rua = np.random.normal(60188, 8000, 31).clip(30000, 95000)

# Tons devolução (10% de média)
tons_dev = tons_rua * (dev_pct / 100)

# Transportadoras fictícias com volumes reais
transportadoras = {
    'Transp. A': {'volumes_dev': [23.4, 8.2, 9.1, 7.3, 11.2, 6.8, 10.4, 9.9, 8.7, 13.1, 9.2, 10.0],
                  'meses': ['Jun','Jul','Ago','Set','Out','Nov','Dez','Jan','Fev','Mar','Abr','Mai']},
    'Transp. B': {'volumes_dev': [5.1, 4.8, 6.2, 5.9, 4.7, 5.1, 4.9, 5.3, 5.0, 4.8, 5.2, 5.6],
                  'meses': None},
    'Transp. C': {'volumes_dev': [8.9, 7.1, 9.3, 6.8, 10.2, 7.4, 8.8, 9.1, 7.6, 8.3, 9.0, 10.2],
                  'meses': None},
    'Transp. D': {'volumes_dev': [3.2, 4.1, 3.8, 5.0, 3.6, 4.2, 3.9, 4.8, 3.7, 4.1, 3.5, 4.0],
                  'meses': None},
}

motivos = {
    'Endereço não encontrado': 31,
    'Cliente ausente': 22,
    'Recusa de recebimento': 18,
    'Avaria no transporte': 11,
    'Janela de entrega vencida': 9,
    'Pedido cancelado': 6,
    'Outros': 3,
}

# ──────────────────────────────────────────────
# 2. VISUALIZAÇÕES
# ──────────────────────────────────────────────

fig = plt.figure(figsize=(22, 26), facecolor=BG)
gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.50, wspace=0.32,
                       left=0.05, right=0.97, top=0.95, bottom=0.04)

fig.text(0.5, 0.972, 'DASHBOARD DEVOLUÇÃO × REENTREGA — CDDNPA',
         fontsize=20, color=TEXTO, ha='center', fontweight='bold', fontfamily='monospace')
fig.text(0.5, 0.962,
         'Maio 2025  |  Meta SLA: 5%  |  Realizado: 10%  |  Emanoel Cavalcante',
         fontsize=10, color=MUTED, ha='center', fontfamily='monospace')

# ── KPI Cards ──
ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.set_facecolor(BG); ax_kpi.axis('off')
kpis = [
    ('10%', 'Taxa Devolução\nMai/25 (SLA 5%)', VERMELHO),
    ('123.430', 'Tons Devolvidas\nno Mês', AMARELO),
    ('23.764', 'Caixas\nDevolvidas', AMARELO),
    ('21%', 'Pico Máximo\n(02/05)', VERMELHO),
    ('60.188', 'Média Tons\nRua/Dia', AZUL),
]
for i, (val, lbl, cor) in enumerate(kpis):
    x = 0.09 + i * 0.20
    ax_kpi.text(x, 0.72, val, transform=ax_kpi.transAxes,
                fontsize=20, color=cor, ha='center', fontweight='bold', fontfamily='monospace')
    ax_kpi.text(x, 0.18, lbl, transform=ax_kpi.transAxes,
                fontsize=8.5, color=MUTED, ha='center', fontfamily='monospace')
    if i < 4:
        ax_kpi.axvline(x=0.20*(i+1)-0.02, color=BORDER, lw=0.8, alpha=0.4)
ax_kpi.set_title('INDICADORES CHAVE — DEVOLUÇÃO MAIO/2025', color=TEXTO,
                 fontsize=11, fontfamily='monospace', pad=10, loc='left')

# ── % Devolução por dia ──
ax1 = fig.add_subplot(gs[1, :])
ax1.set_facecolor(SURFACE)
cores_bar = [VERMELHO if v > 15 else AMARELO if v > 8 else AZUL for v in dev_pct]
ax1.bar(dias, dev_pct, color=cores_bar, width=0.7, zorder=3)
ax1.axhline(5, color=VERDE, linewidth=2, linestyle='--', label='SLA Meta 5%', zorder=4)
ax1.axhline(10, color=AMARELO, linewidth=1.5, linestyle=':', label='Média Mês 10%', alpha=0.8, zorder=4)
ax1.fill_between(dias, dev_pct, 5, where=[v > 5 for v in dev_pct],
                  alpha=0.08, color=VERMELHO)
ax1.annotate('PICO: 21%\n(02/05)', xy=(2, 21), xytext=(4, 24),
             fontsize=9, color=VERMELHO, fontfamily='monospace', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color=VERMELHO, lw=1.5))
ax1.annotate('PICO: 15%\n(21/05)', xy=(21, 15), xytext=(23, 18),
             fontsize=9, color=AMARELO, fontfamily='monospace', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color=AMARELO, lw=1.5))
ax1.set_facecolor(SURFACE)
ax1.tick_params(colors=MUTED, labelsize=9)
ax1.spines[:].set_color(BORDER)
ax1.set_xlabel('Dia do mês (Maio 2025)', color=MUTED, fontsize=9)
ax1.set_ylabel('% Devolução', color=MUTED, fontsize=9)
ax1.set_title('% DEVOLUÇÃO POR DIA — MAIO 2025  |  Meta SLA 5%',
              color=TEXTO, fontsize=11, fontfamily='monospace', pad=8)
ax1.legend(fontsize=9, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)

# ── Tons por dia (Rua vs Devolução) ──
ax2 = fig.add_subplot(gs[2, 0])
ax2.set_facecolor(SURFACE)
ax2.fill_between(dias, tons_rua/1000, alpha=0.3, color=AZUL, label='Tons Rua')
ax2.plot(dias, tons_rua/1000, color=AZUL, linewidth=1.5)
ax2.fill_between(dias, tons_dev/1000, alpha=0.5, color=VERMELHO, label='Tons Devolvidas')
ax2.plot(dias, tons_dev/1000, color=VERMELHO, linewidth=1.5)
ax2.set_facecolor(SURFACE)
ax2.tick_params(colors=MUTED, labelsize=9)
ax2.spines[:].set_color(BORDER)
ax2.set_title('TONS RUA × TONS DEVOLUÇÃO — MAIO 2025',
              color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax2.set_ylabel('Toneladas (mil)', color=MUTED, fontsize=9)
ax2.legend(fontsize=8, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED)

# ── Motivos de devolução ──
ax3 = fig.add_subplot(gs[2, 1])
ax3.set_facecolor(SURFACE)
motivos_sorted = dict(sorted(motivos.items(), key=lambda x: x[1]))
cores_m = [VERDE if v < 10 else AMARELO if v < 20 else VERMELHO for v in motivos_sorted.values()]
ax3.barh(list(motivos_sorted.keys()), list(motivos_sorted.values()),
         color=cores_m)
ax3.set_facecolor(SURFACE)
ax3.tick_params(colors=MUTED, labelsize=8)
ax3.spines[:].set_color(BORDER)
ax3.set_title('MOTIVOS DE DEVOLUÇÃO — % (Simulado)',
              color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
for i, v in enumerate(motivos_sorted.values()):
    ax3.text(v + 0.3, i, f'{v}%', va='center', color=TEXTO,
             fontsize=8, fontfamily='monospace')

# ── Evolução % devolução por transportadora ──
ax4 = fig.add_subplot(gs[3, :])
ax4.set_facecolor(SURFACE)
meses_12 = ['Jun','Jul','Ago','Set','Out','Nov','Dez','Jan','Fev','Mar','Abr','Mai']
cores_t = [VERMELHO, AZUL, ROXO, AMARELO]
for i, (nome, dados) in enumerate(transportadoras.items()):
    ax4.plot(meses_12, dados['volumes_dev'], color=cores_t[i],
             linewidth=2, marker='o', markersize=5, label=nome)
ax4.axhline(5, color=VERDE, linewidth=1.5, linestyle='--', label='SLA Meta 5%')
ax4.fill_between(range(12), [5]*12, alpha=0.05, color=VERDE)
ax4.set_xticks(range(12)); ax4.set_xticklabels(meses_12)
ax4.set_facecolor(SURFACE)
ax4.tick_params(colors=MUTED, labelsize=9)
ax4.spines[:].set_color(BORDER)
ax4.set_title('% DEVOLUÇÃO POR TRANSPORTADORA — Últimos 12 meses  |  Rastreamento de recorrência',
              color=TEXTO, fontsize=10, fontfamily='monospace', pad=8)
ax4.legend(fontsize=9, facecolor=SURFACE, edgecolor=BORDER, labelcolor=MUTED, ncol=5)
ax4.set_ylabel('% Devolução', color=MUTED, fontsize=9)

# Análise: Transp. A claramente problemática
ax4.annotate('Transp. A\nacima do SLA\nna maioria dos meses',
             xy=(11, transportadoras['Transp. A']['volumes_dev'][-1]),
             xytext=(8, 18),
             fontsize=8, color=VERMELHO, fontfamily='monospace',
             arrowprops=dict(arrowstyle='->', color=VERMELHO, lw=1.2))

fig.text(0.5, 0.022,
         'Fonte: Reunião de Performance Operacional CDDNPA – Maio 2025  |  Autor: Emanoel Cavalcante  |  github.com/EmanoelInC',
         ha='center', color=MUTED, fontsize=8, fontfamily='monospace')

plt.savefig('dashboard_devolucao_reentrega.png', dpi=150, bbox_inches='tight',
            facecolor=BG, edgecolor='none')
print("✅ Gráfico salvo: dashboard_devolucao_reentrega.png")
plt.show()
