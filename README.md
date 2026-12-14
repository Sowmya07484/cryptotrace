&#x20;\<p align="center">   \<img src="assets/cryptotrace-hero.webp" alt="CryptoTrace - Blockchain Investigation" width="100%"> \</p>

\<p align="center">   \*\*Trace. Understand. Connect. Assess.\*\*

An Ethereum wallet investigation platform for exploring transaction flows, connected wallets, entity labels and explainable risk indicators.

\</p>

\<p align="center">   \<a href="[https://github.com/Sowmya07484/cryptotrace](https://github.com/Sowmya07484/cryptotrace)">     \<img src="[https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge\&logo=github)" />   \</a>   \<a href="[https://cryptotrace-one.vercel.app/](https://cryptotrace-one.vercel.app/)">     \<img src="[https://img.shields.io/badge/Live-Demo-2563EB?style=for-the-badge&logo=vercel](https://img.shields.io/badge/Live-Demo-2563EB?style=for-the-badge\&logo=vercel)" />   \</a>   \<img src="[https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi](https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge\&logo=fastapi)" />   \<img src="[https://img.shields.io/badge/React-Vite-646CFF?style=for-the-badge&logo=react](https://img.shields.io/badge/React-Vite-646CFF?style=for-the-badge\&logo=react)" /> \</p>

---

## Overview

CryptoTrace transforms Ethereum transaction data into an investigation-oriented view of wallet relationships and on-chain activity.

Given a wallet address, the platform retrieves transaction records, discovers connected wallets through bounded multi-hop traversal, constructs a relationship graph, enriches addresses using public labels and generates behavioural and risk indicators.

The goal is to make blockchain activity easier to explore and interpret without manually navigating multiple transaction pages.

## Application Preview

### Dashboard

\<p align="center">
&#x20; \<img src="screenshots/dashboard.png" alt="CryptoTrace Dashboard" width="100%">
\</p>

### Wallet Investigation Graph

\<p align="center">
&#x20; \<img src="screenshots/investigation-graph.png" alt="CryptoTrace Wallet Investigation Graph" width="100%">
\</p>

### Wallet Analysis

\<p align="center">
&#x20; \<img src="screenshots/wallet-analysis.png" alt="CryptoTrace Wallet Analysis" width="100%">
\</p>

## The Problem

Blockchain transactions are publicly accessible, but following the movement of funds across connected wallets can be difficult.

Investigating wallet activity often involves switching between explorers, transaction records, token transfers and address-label sources.

CryptoTrace brings these investigation steps together in one workflow.

## Core Features

- **Multi-Hop Wallet Tracing:** Explore connected wallets through outgoing transactions across multiple hops.
- **Transaction Intelligence:** Retrieve normal transactions, internal transactions and ERC-20 token transfers.
- **Wallet Relationship Graph:** Represent discovered wallet connections through transaction edges.
- **Entity Identification:** Match known Ethereum addresses using the open-source `eth-labels` dataset.
- **Behavioural Analysis:** Analyze wallet activity and transaction relationships.
- **Risk Intelligence:** Generate wallet-level risk factors and scores from analytical signals.
- **Investigation Dashboard:** Explore transaction data, connected wallets and analytical results in one interface.

## Investigation Workflow

```text
Ethereum Wallet Address
          |
          v
    Etherscan API V2
          |
          v
  Transaction Retrieval
          |
    +-----+------+
    |     |      |
    v     v      v
  Normal Internal ERC-20
   Txns    Txns Transfers
    |     |      |
    +-----+------+
          |
          v
   Multi-Hop Traversal
          |
          v
  Wallet Relationship Graph
          |
    +-----+------+
    |     |      |
    v     v      v
  Entity Behaviour Wallet
  Lookup Analysis Analysis
    |     |      |
    +-----+------+
          |
          v
     Risk Factors
          |
          v
    Wallet Risk Scores
          |
          v
 Investigation Dashboard
```

## System Architecture

```text
       React + Vite Frontend
                |
             REST API
                |
                v
          FastAPI Backend
                |
       +--------+---------+
       |        |         |
       v        v         v
   Etherscan  Entity   Analytics
     API     Dataset    Engine
       |        |         |
       v        v         v
   Ethereum  eth-labels Behaviour +
   Activity   CSV Data   Risk Analysis
       |        |         |
       +--------+---------+
                |
                v
       Investigation Results
                |
                v
          Dashboard UI
```

## Technology Stack

| Layer               | Technologies                                       |
| ------------------- | -------------------------------------------------- |
| Frontend            | React, Vite, JavaScript, CSS                       |
| Backend             | Python, FastAPI, Uvicorn                           |
| API                 | REST API                                           |
| Blockchain          | Ethereum Mainnet                                   |
| Blockchain Data     | Etherscan API V2                                   |
| Entity Intelligence | eth-labels dataset                                 |
| Analytics           | Behavioural analysis, risk factors, wallet scoring |
| Deployment          | Vercel                                             |

## Investigation API

**Endpoint**

```http
POST /investigate
```

**Example request**

```json
{
  "wallet_address": "0xYourEthereumWallet",
  "max_hops": 2
}
```

**Response structure**

```text
wallet_address
network
max_hops
wallets
edges
transactions
tracing
analytics
```

The analytics object includes:

- `behavioral_analysis`
- `entity_analysis`
- `wallet_behavior`
- `risk_factors`
- `wallet_risks`

Interactive API documentation is available at `/docs`.

## Data Sources

**Ethereum Mainnet**

Public blockchain activity used for wallet investigation.

[ethereum.org](https://ethereum.org/)

**Etherscan API V2**

Used to retrieve normal transactions, internal transactions and ERC-20 token transfers.

[API Documentation](https://docs.etherscan.io/)

**eth-labels**

An open-source Ethereum address-label dataset used for known-entity identification.

[GitHub – eth-labels](https://github.com/dawsbot/eth-labels)

Dataset location:

```text
backend/data/eth-labels/data/csv/accounts.csv
```

## Project Structure

```text
cryptotrace/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   └── services/
│   │       ├── blockchain.py
│   │       └── tracer.py
│   │
│   ├── intelligence/
│   │   ├── behavioral_analysis.py
│   │   ├── entity/
│   │   ├── wallet_behavior.py
│   │   ├── risk_factors.py
│   │   └── risk_scoring.py
│   │
│   ├── data/
│   │   └── eth-labels/
│   ├── requirements.txt
│   └── .env
│
├── src/
│   ├── components/
│   ├── pages/
│   └── ...
│
├── public/
├── assets/
├── screenshots/
├── package.json
├── vite.config.js
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.x
- Node.js and npm
- Git
- Etherscan API key

### 1. Clone the Repository

```bash
git clone https://github.com/Sowmya07484/cryptotrace.git
cd cryptotrace
```

### 2. Backend Setup

```bash
cd backend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file inside `backend/`:

```env
ETHERSCAN_API_KEY=your_api_key_here
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal at the project root:

```bash
npm install
npm run dev
```

Open the local URL displayed by Vite.

## Current Investigation Limits

- Traversal depth is controlled by `max_hops`.
- The current implementation retrieves up to 20 records per transaction category for each wallet.
- A maximum of 10 wallets are queued per next hop.
- Wallet discovery follows outgoing transactions.
- Entity identification depends on the coverage of the local address-label dataset.

The resulting graph is not necessarily a complete representation of every transaction associated with an address.

## Future Scope

- Multi-chain wallet investigations
- Expanded address intelligence datasets
- Advanced graph analytics
- Temporal transaction analysis
- Investigation reports and exports
- Watchlists and continuous monitoring
- Case management and collaboration
- Improved transaction ingestion and pagination
- Advanced anomaly detection

## Team CryptoTrace

| # | Team Member         |
| - | ------------------- |
| 1 | Sowmya Nali Venkata |
| 2 | Rumiza M Sutar      |
| 3 | Safa Fatima         |
| 4 | Hafsa Nayeem        |
| 5 | Afifa Zareen        |
| 6 | Afifa Ahmed         |

## Project Links

- **GitHub:** [Sowmya07484/cryptotrace](https://github.com/Sowmya07484/cryptotrace)
- **Live Application:** [CryptoTrace](https://cryptotrace-one.vercel.app/)
- **Etherscan:** [etherscan.io](https://etherscan.io/)
- **Entity Dataset:** [eth-labels](https://github.com/dawsbot/eth-labels)

## Disclaimer

CryptoTrace is a research and hackathon project intended for educational and analytical purposes.

Its risk scores and behavioural indicators are analytical signals, not definitive accusations or proof of illicit activity. A high-risk score should be treated as a reason for further investigation, not a conclusion about a wallet owner.

---

\<p align="center">

### CryptoTrace

**Trace the flow. Understand the network. Investigate the risk.**

\</p>
