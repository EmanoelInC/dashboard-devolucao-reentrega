# 🚛 Dashboard Devolução × Reentrega — CDDNPA

> Análise diária de devoluções vs. SLA contratual na operação de Cross-Docking do CDDNPA (Maio 2025) — baseada em dados reais da Reunião de Performance Operacional.

---

## 🎯 O contexto real

Em Maio/2025, a taxa de devolução do CDDNPA atingiu **10% — o dobro do SLA contratual de 5%**. Dois picos críticos foram identificados e rastreados:

- **02/05: 21%** de devolução (pico máximo do mês)
- **21/05: 15%** de devolução (segundo pico)

Total devolvido: **123.430 tons** e **23.764 caixas** no mês.

Este dashboard foi desenvolvido para rastrear a causa, identificar as transportadoras com maior incidência e estruturar o plano de ação.

---

## 📊 Painéis incluídos

| Painel | O que mostra |
|---|---|
| KPI Cards | Taxa mensal, tons devolvidas, caixas, pico máximo |
| % Devolução por dia | Evolução diária com destaque nos picos (02/05 e 21/05) |
| Tons Rua × Tons Devolução | Volume expedido vs. retornado por dia |
| Motivos de devolução | Distribuição % dos principais motivos |
| Evolução por transportadora | 12 meses de rastreamento — identifica reincidência |

---

## 💡 Conceitos demonstrados

- **SLA Monitoring** — acompanhamento diário vs. meta contratual
- **Identificação de picos** — anomalias sinalizadas automaticamente
- **Rastreamento por transportadora** — responsabilização e histórico
- **Gestão de Problemas** — lógica idêntica ao ITIL aplicada em logística

---

## 🚀 Como executar

```bash
git clone https://github.com/EmanoelInC/dashboard-devolucao-reentrega.git
cd dashboard-devolucao-reentrega
pip install pandas matplotlib numpy
python dashboard_devolucao.py
```

O script gera `dashboard_devolucao_reentrega.png` com o dashboard completo.

---

## 🔗 Transferibilidade para TI

A lógica de rastreamento diário de devolução é idêntica ao **monitoramento de disponibilidade em TI**:

- Identificar desvio do SLA → rastrear causa → responsabilizar → prevenir reincidência
- Aqui eram caminhões e toneladas. Em TI, são tickets e tempo de resolução.

---

*Fonte: Reunião de Performance Operacional CDDNPA – Maio 2025*
*Autor: Emanoel Cavalcante · [emanoelinc.github.io](https://emanoelinc.github.io)*
