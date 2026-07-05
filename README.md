# Lost Quotation Analysis — FY 2026-27

> An **ERPNext Insights** dashboard that turns the sales quotation pipeline into a win/loss control tower — tracking win rate, ranking loss reasons by value, mapping which branches lose to which causes, and flagging repeat-loss accounts for recovery.

![ERPNext Insights](https://img.shields.io/badge/ERPNext%20Insights-0089FF?style=flat&logo=frappe&logoColor=white)
![Sales Analytics](https://img.shields.io/badge/Sales%20Analytics-2874A6?style=flat)
![Win--Loss Analysis](https://img.shields.io/badge/Win--Loss%20Analysis-e63946?style=flat)

<!--
  Dashboard below is a SYNTHETIC RECONSTRUCTION (fake data) that mirrors the real
  ERPNext Insights layout. No company data is shown. Rebuild via scripts/render_dashboard.py
-->
![Lost Quotation Dashboard](assets/lost_quotation_dashboard.jpg)

> ⚠️ **Data note:** the dashboard above is a **synthetic reconstruction** that mirrors the real ERPNext Insights report's layout and metric structure. It uses generated data — **no Banaraswala Wire Mesh customer names, staff or financials are shown.** Regenerate it with [`scripts/render_dashboard.py`](scripts/render_dashboard.py).

---

## 📖 Overview

In a B2B / OEM manufacturing sales cycle, deals are won and lost as **quotations** — and revenue quietly leaks through quotes that are lost to price, indecision, or slow follow-up. This dashboard answers the questions a sales head needs weekly:

- **How healthy is our win rate**, and is it improving?
- **Why are we losing** — and which reasons cost the most money (not just the most count)?
- **Which branches lose to which causes**, so coaching is targeted?
- **Which accounts keep losing repeatedly**, so they can be prioritised for recovery?

Built entirely in **ERPNext Insights** on live Sales Quotation data.

---

## 🎯 Business Problem

- 📉 **Revenue leaking through lost quotations** with no single view of how much or why.
- 🧩 **Loss reasons uncategorised** — "we lost it" with no structured cause analysis.
- 🗺️ **No branch-level accountability** — which branch loses to price vs. delivery vs. indecision?
- 🔁 **Repeat losses invisible** — the same accounts churning quotes without anyone noticing.

---

## 📊 What the Dashboard Tracks

**Headline KPIs:** Total / Ordered / Open / Lost quotations · Total / Ordered / Open-pipeline / Lost value · **Win Rate %** · **Lost Rate %** (each with period-over-period movement).

**Analytical views:**

| View | What it reveals |
|---|---|
| **Product-wise loss** (donut) | Which product lines concentrate the lost volume |
| **Branch → Lost Category** (Sankey) | How each branch's losses flow into causes (Price, Internal, No Decision, Delivery, Competition, Commercial, Product) |
| **Lost Reasons by value** (bar) | The loss causes ranked by *rupee impact*, not count — so effort follows money |
| **Total vs Won vs Lost** (monthly) | Win/loss value trend across the quarter |
| **Product vs Lost-Qo vs Lost-Value** (scatter) | High-value-loss products worth protecting |
| **Risk Flag — Item Wise** | Accounts bucketed **One-Time / Starting to Repeat / Repeated Loss** for recovery targeting |
| **Lost Qo — Item-wise table** | Line-level detail with lost category, risk flag, and recovery status |

---

## 💡 Analytical Highlights

- **Win rate is tracked with directional movement**, not as a static number — the dashboard shows whether the pipeline is getting healthier month over month.
- **Loss reasons are ranked by value, not frequency** — a handful of high-value "Price" and "No Decision" losses matter more than many small ones, and the bar chart makes that obvious.
- **The Sankey flow ties cause to branch**, converting "we lost some deals" into "*this* branch loses disproportionately to *this* reason" — an actionable coaching signal.
- **The risk-flag engine surfaces repeat-loss accounts** (One-Time vs Starting-to-Repeat vs Repeated Loss), so recovery effort targets patterns, not one-offs.

---

## 🗃️ Data & Confidentiality

- **Source:** ERPNext — *Quotation* doctype (customer, sales person, product group, item code, value, status, lost reason, quotation date).
- **Tool:** ERPNext Insights (native query builder, charts, and dashboard).
- ⚠️ **The production report contains confidential customer, staff and financial data. Specific figures and names are withheld here.** For a public portfolio, pair this README with a **synthetic reconstruction** or a **redacted** screenshot.

---

## 🧰 Skills & Tools Used

**BI & Visualisation**
`ERPNext Insights` · `Dashboard design` · `Sankey / flow analysis` · `KPI cards with trend indicators` · `Scatter & distribution analysis`

**Sales Analytics**
`Win/Loss Analysis` · `Lost-reason categorisation` · `Value-weighted (not count-weighted) analysis` · `Pipeline analytics` · `Repeat-loss risk flagging`

**Data & Modelling**
`Quotation data modelling` · `Category/branch dimensioning` · `Aggregation & measures in Insights`

**Business Analysis**
`Requirements gathering (sales-head KPIs)` · `Branch-level accountability design` · `Revenue-recovery framing` · `Data-driven decision support`

---

## 🏢 Business Impact

- **A single win/loss control tower** replacing scattered, gut-feel loss tracking.
- **Loss effort now follows the money** — value-ranked reasons focus the team on the costliest leaks.
- **Branch-level cause visibility** enables targeted coaching instead of blanket pressure.
- **Repeat-loss flags** turn recovery into a prioritised, pattern-based workflow.

---

## 🚀 Future Improvements

- **Predictive win-probability** scoring per open quotation.
- **Automated alerts** when a high-value quotation ages past a follow-up threshold.
- **Recovery attribution** — track flagged-account outreach through to re-order.

---

<p align="center">
  <strong>Abilash K S</strong> · Business & Data Analyst<br>
  <a href="https://portfolio-abilash-ks.vercel.app/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/abilash-k-s/">LinkedIn</a> ·
  <a href="mailto:abilash.connect@zohomail.in">Email</a>
</p>
