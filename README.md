 <p align="center">
  <img src="assets/hero.webp" alt="CryptoTrace - Blockchain Investigation" width="100%">
</p>

<p align="center">
 
A blockchain investigation platform for tracing cryptocurrency transactions, exploring connected wallets and generating analytical intelligence for crypto fraud investigations.

**Smart India Hackathon 2026 | SIH 26183**

</p>

<p align="center">
  <a href="https://github.com/Sowmya07484/cryptotrace">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" />
  </a>
  <a href="https://cryptotrace-one.vercel.app/">
    <img src="https://img.shields.io/badge/Live-Demo-2563EB?style=for-the-badge&logo=vercel" />
  </a>
  <img src="https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/React-Vite-646CFF?style=for-the-badge&logo=react" />
</p>

---

## 1. Overview

CryptoTrace is a blockchain investigation platform developed for **Smart India Hackathon 2026 – SIH 26183: Real-Time Crypto Fraud Attribution System**.

The platform transforms Ethereum transaction data into connected wallet networks, entity information and risk indicators to support cryptocurrency fraud investigations.

Users can investigate an Ethereum wallet address, trace connected wallets across multiple hops, explore transaction relationships and view analytical results through an interactive dashboard.

## 2. Problem Statement

**SIH 26183 – Real-Time Crypto Fraud Attribution System**

- **Organization:** Ministry of Home Affairs
- **Department:** Indian Cyber Crime Coordination Centre (I4C)
- **Category:** Software – Blockchain and Cybersecurity

Cryptocurrency fraud investigations often begin with a wallet address reported by a victim. However, tracing the movement of funds across multiple intermediary wallets is challenging.

Investigators need a system that can trace transactions, identify known entities, analyze wallet relationships and generate actionable intelligence to support further investigation.

## 3. Proposed Solution

CryptoTrace brings blockchain transaction retrieval, multi-hop wallet tracing, entity identification and risk analysis into a unified investigation workflow.

The platform:

- Accepts an Ethereum wallet address as input.
- Retrieves normal, internal and ERC-20 transaction records.
- Discovers connected wallets through outgoing transactions.
- Builds a wallet relationship graph.
- Identifies known addresses using public entity-label data.
- Generates behavioural analysis and wallet-level risk indicators.
- Presents investigation results through a dashboard.

## 4. Key Features

- **Multi-Hop Wallet Tracing:** Explores connected wallets through outgoing transactions across multiple hops.
- **Transaction Intelligence:** Retrieves normal ETH transactions, internal transactions and ERC-20 token transfers.
- **Wallet Relationship Graph:** Visualizes discovered wallet connections and transaction relationships.
- **Entity Identification:** Matches known Ethereum addresses using the `eth-labels` dataset.
- **Behavioural Analysis:** Examines wallet activity and transaction relationships.
- **Risk Intelligence:** Generates wallet-level analytical risk factors and scores.
- **Investigation Dashboard:** Presents transaction data, connected wallets and analysis in one interface.

## 5. Application Screenshots

**5.1 Dashboard**

<p align="center">
  <img src="screenshots/dashboard.png" alt="CryptoTrace Dashboard" width="100%">
</p>

**5.2 Wallet Investigation Graph**

<p align="center">
  <img src="screenshots/investigation-graph.png" alt="CryptoTrace Wallet Investigation Graph" width="100%">
</p>

**5.3 Wallet Analysis**

<p align="center">
  <img src="screenshots/wallet-analysis.png" alt="CryptoTrace Wallet Analysis" width="100%">
</p>

## 6. Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Backend | Python, FastAPI, Uvicorn |
| API Communication | REST API |
| Blockchain Network | Ethereum Mainnet |
| Blockchain Data | Etherscan API V2 |
| Entity Intelligence | eth-labels dataset |
| Analytics | Behavioural analysis, risk factors, wallet scoring |
| Deployment | Vercel |

## 7. System Architecture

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

## 8. Investigation Workflow

```text
    Ethereum Wallet Address
               |
               v
        Etherscan API V2
               |
               v
      Transaction Retrieval
               |
       +-------+--------+
       |       |        |
       v       v        v
     Normal Internal  ERC-20
      Txns    Txns   Transfers
       |       |        |
       +-------+--------+
               |
               v
       Multi-Hop Traversal
               |
               v
     Wallet Relationship Graph
               |
       +-------+--------+
       |       |        |
       v       v        v
     Entity Behaviour Wallet
     Lookup Analysis Analysis
       |       |        |
       +-------+--------+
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

## 9. Data Sources

**Ethereum Mainnet**

Public blockchain transaction activity used for wallet investigations.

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

## 10. API Reference

**Investigation Endpoint**

```http
POST /investigate
```

**Request Example**

```json
{
  "wallet_address": "0xYourEthereumWallet",
  "max_hops": 2
}
```

**Response Structure**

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

The analytics response includes:

- `behavioral_analysis`
- `entity_analysis`
- `wallet_behavior`
- `risk_factors`
- `wallet_risks`

FastAPI documentation:

```text
http://localhost:8000/docs
```

## 11. Project Structure

```text
cryptotrace/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   └── services/
│   │
│   ├── intelligence/
│   │   └── entity/
│   │
│   ├── data/
│   │   └── eth-labels/
│   │
│   ├── requirements.txt
│   └── .env
│
├── src/
│   ├── components/
│   └── pages/
│
├── public/
├── assets/
│   └── hero.webp
├── screenshots/
│   ├── dashboard.png
│   ├── investigation-graph.png
│   └── wallet-analysis.png
│
├── package.json
├── vite.config.js
└── README.md
```

## 12. Getting Started

**Prerequisites**

- Python 3.x
- Node.js and npm
- Git
- Etherscan API key

**Step 1: Clone the Repository**

```bash
git clone https://github.com/Sowmya07484/cryptotrace.git
cd cryptotrace
```

**Step 2: Backend Setup**

```bash
cd backend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file inside the backend directory:

```env
ETHERSCAN_API_KEY=your_api_key_here
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

**Step 3: Frontend Setup**

Open another terminal at the frontend project root:

```bash
npm install
npm run dev
```

Open the local URL provided by Vite.

## 13. Current Implementation Scope

- Ethereum Mainnet transaction investigation.
- Up to 20 records per transaction category for each wallet in the current retrieval implementation.
- Configurable traversal depth through `max_hops`.
- A maximum of 10 wallets queued per next hop.
- Wallet discovery through outgoing transactions.
- Entity identification based on the coverage of the local address-label dataset.

The current prototype does not claim complete multi-chain tracing, direct NCRP or SAHYOG integration, exchange KYC retrieval or automatic fund freezing.

## 14. Future Scope

- Multi-chain wallet investigation and cross-chain fund tracing.
- Expanded exchange and VASP address intelligence.
- Advanced wallet clustering and intermediary detection.
- Transaction typology and recurring pattern detection.
- NCRP complaint intake integration.
- SAHYOG information-request workflow integration.
- Automated alerts and risk categorization.
- Investigation reports and case management.
- Continuous wallet monitoring.

## 15. Team Members

| No. | Team Member |
|---:|---|
| 1 | Sowmya Nali Venkata |
| 2 | Rumiza M Sutar |
| 3 | Safa Fatima |
| 4 | Hafsa Nayeem |
| 5 | Afifa Zareen |
| 6 | Afifa Ahmed |

## 16. Project Links

<p align="center">
  <a href="https://github.com/Sowmya07484/cryptotrace">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" />
  </a>
  <a href="https://cryptotrace-one.vercel.app/">
    <img src="https://img.shields.io/badge/Live-Demo-2563EB?style=for-the-badge&logo=vercel&logoColor=white" />
  </a>
  <a href="https://etherscan.io/">
    <img src="https://img.shields.io/badge/Ethereum-Explorer-627EEA?style=for-the-badge&logo=ethereum&logoColor=white" />
  </a>
  <a href="https://github.com/dawsbot/eth-labels">
    <img src="https://img.shields.io/badge/eth--labels-Dataset-6C5CE7?style=for-the-badge&logo=github&logoColor=white" />
  </a>
</p>

## 17. Disclaimer

CryptoTrace is a Smart India Hackathon project developed for research, demonstration and educational purposes.

Behavioural indicators and risk scores are analytical signals intended to support investigation. They do not establish criminal activity or identify the real-world owner of an anonymous wallet.

---
**Smart India Hackathon 2026 | SIH 26183**

</p>

## Backend reliability and verification

Initialize the label dataset with `git submodule update --init`. Without it,
entity labels are unavailable and wallets are reported as unknown. Set
`ETHERSCAN_API_KEY` in the environment or in the untracked `backend/.env`;
environment values take precedence.

From `backend/`, run `python -m unittest discover -s tests` and start the API
with `uvicorn app.main:app`. The tests use mocked provider responses and do
not require a key. Investigation accepts a 0x-prefixed 40-digit hex address
and `max_hops` from 0 to 2. Invalid requests return 422; unavailable provider
data returns 502 and missing configuration returns 503. A trace uses at most
20 records per transaction category per wallet and at most 10 wallets per hop.

### Request limits, caching and logs

The investigation endpoint allows 10 requests per client per minute and
returns HTTP 429 with a Retry-After header when the limit is reached. Health
checks remain available. Client addresses come from the ASGI server, so configure
trusted proxy settings correctly when deploying behind a reverse proxy.

Public Ethereum transaction results are cached in memory for 30 seconds,
with up to 512 wallet queries. Concurrent requests for the same wallet and
pagination share provider work. Failures are not cached. The cache can be
cleared with `transaction_cache.clear()` when the process needs invalidation.

These limits and the cache apply per process and reset on restart. Multiple
instances need a shared store for global enforcement. Structured JSON events
include request IDs, durations, status and provider outcomes. Wallet addresses
and API keys are excluded from these events.
