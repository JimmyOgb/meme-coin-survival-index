# 🐸 Meme Coin Survival Index

> A GenLayer Intelligent Contract that uses live web data and multi-node AI consensus to score any meme coin's long-term survival probability — trustless, on-chain, and degen-approved.

[![GenLayer Studio](https://img.shields.io/badge/GenLayer_Studio-Open_Contract-39ff14?style=for-the-badge&logoColor=black)](https://studio.genlayer.com/?import-contract=0x3b241AC46F91F35a4948F31C8d5FC049536b4b54)
[![Network](https://img.shields.io/badge/Network-GenLayer_Studionet-ff2d9b?style=for-the-badge)](https://studio.genlayer.com)
[![License](https://img.shields.io/badge/License-MIT-00ffff?style=for-the-badge)](LICENSE)

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Live Deployment](#-live-deployment)
- [How It Works](#-how-it-works)
- [Contract Architecture](#-contract-architecture)
- [Methods](#-methods)
- [Frontend](#-frontend)
- [Getting Started](#-getting-started)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)

---

## 🌐 Overview

**Meme Coin Survival Index** is a GenLayer Intelligent Contract that analyzes any meme coin's real-world community health and produces a trustless AI-validated survival score stored permanently on-chain.

Submit a ticker, website URL, and Twitter handle. Five independent validator nodes each fetch the live website content and run LLM analysis — evaluating community activity, development legitimacy, social sentiment authenticity, and cultural momentum. All nodes must agree before the score is committed.

**Score interpretation:**
- 🟢 **70–100** — Survivor. Strong organic community, genuine momentum
- 🟡 **40–69** — Watch List. Mixed signals, monitor closely
- 🔴 **0–39** — REKT. Dead project, abandoned, or bot-manipulated

---

## 🚀 Live Deployment

| Resource | Link |
|---|---|
| **Contract on GenLayer Studio** | [0x3b241AC46F91F35a4948F31C8d5FC049536b4b54](https://studio.genlayer.com/?import-contract=0x3b241AC46F91F35a4948F31C8d5FC049536b4b54) |
| **Network** | GenLayer Studionet |
| **Contract Address** | `0x3b241AC46F91F35a4948F31C8d5FC049536b4b54` |

---

## ⚙️ How It Works

```
update_survival_score(ticker, website_url, twitter_handle)
                │
                ▼
    evaluate_meme_health() inner function
                │
                ├── gl.nondet.web.render(website_url, mode="text")
                │   fetches up to 3000 chars of live web content
                │
                ├── gl.nondet.exec_prompt(prompt)
                │   5 validator nodes each independently evaluate:
                │   · Community activity and engagement signals
                │   · Development activity and project legitimacy
                │   · Social sentiment — authentic vs bot-manipulated
                │   · Cultural momentum and meme staying power
                │
                └── gl.eq_principle.strict_eq()
                    All 5 nodes must return identical JSON
                            │
                    ┌───────┴────────────┐
                 AGREE               DISAGREE
                    │                    │
              state committed        tx rejected
              survival_score
              vibe_summary
              risk_level
```

---

## 🏗️ Contract Architecture

```python
class MemeCoinSurvivalIndex(gl.Contract):
    state: TreeMap[str, str]
```

### Storage Design

| Key | Value | Description |
|---|---|---|
| `"owner"` | `"0xOwner…"` | Contract deployer |
| `"coin:PEPE"` | JSON string | Assessment record for PEPE |
| `"coin:DOGE"` | JSON string | Assessment record for DOGE |

### Assessment Record Schema

```json
{
  "ticker":         "PEPE",
  "survival_score": 82,
  "vibe_summary":   "Massive organic community…",
  "risk_level":     "Low",
  "website_url":    "https://www.pepe.vip/",
  "twitter_handle": "@pepecoineth"
}
```

---

## 📌 Methods

### Write

#### `update_survival_score(ticker, website_url, twitter_handle) → str`
Fetches live data, runs 5-node LLM consensus, stores score on-chain.

#### `remove_coin(ticker) → str`
Admin-only. Removes a coin from the index.

### View

#### `get_token_rating(ticker) → str`
Returns `"Token: $X | Score: N/100 | Risk: X | Vibe: …"`

#### `get_token_full(ticker) → str`
Returns full JSON record.

#### `get_owner() → str`
Returns contract owner address.

---

## 🖥️ Frontend

Neon degen arcade aesthetic — CRT scanlines, Press Start 2P pixel font, neon green glow:

- Scrolling pixel marquee with live scores
- 5-node consensus animation in terminal
- Score result card with animated fill bar and emoji verdict
- Survival Index table sorted by score with glowing risk badges
- Query + Remove panels for all view/write methods

### Running locally

```bash
open frontend/index.html
npx serve frontend/
```

### Deploying

```bash
netlify deploy --prod --dir frontend/
vercel --prod
```

---

## 🏁 Getting Started

### 1. Open in GenLayer Studio
```
https://studio.genlayer.com/?import-contract=0x3b241AC46F91F35a4948F31C8d5FC049536b4b54
```

### 2. Analyze a Survivor
```
ticker:         DOGE
website_url:    https://dogecoin.com
twitter_handle: @dogecoin
```
Expected: Score ≥ 70, Low risk.

### 3. Analyze a Rekt Coin
```
ticker:         RUGPULL
website_url:    https://dead-project.xyz
twitter_handle: @abandoned
```
Expected: Score < 40, High risk.

---

## 📁 Project Structure

```
meme-coin-survival/
├── contract/
│   └── meme_coin_survival_index.py   # GenLayer Intelligent Contract
├── frontend/
│   └── index.html                    # Neon degen arcade dashboard
├── docs/
│   └── architecture.md               # Storage design and consensus notes
├── .gitignore
├── LICENSE
├── package.json
└── README.md
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Blockchain** | GenLayer (L2, Studionet) |
| **Contract Language** | Python (GenLayer Intelligent Contract) |
| **AI Consensus** | `gl.eq_principle.strict_eq` — 5 validator nodes |
| **Web Data** | `gl.nondet.web.render` → project websites live |
| **LLM** | `gl.nondet.exec_prompt` (multi-model via OpenRouter) |
| **Storage** | `TreeMap[str, str]` with prefixed key namespacing |
| **Frontend** | Vanilla HTML / CSS / JS — zero dependencies |
| **Fonts** | Press Start 2P · Exo 2 · JetBrains Mono |

---

## 📜 License

MIT — see [LICENSE](LICENSE) for details.
