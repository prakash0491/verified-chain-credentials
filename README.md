# VerifiedChain Credentials
### A Lightweight Blockchain Framework for Secure Academic Credential Verification

A Python and Docker-based blockchain prototype for issuing and verifying academic credentials with cryptographic integrity, QR code support, and Byzantine Fault Tolerance consensus.

---

## 🔍 Overview

This project implements a hybrid blockchain system to combat academic credential fraud. It uses a network of private validator nodes and a public verification node, enabling institutions to issue tamper-proof digital degree certificates while allowing anyone to verify them using just a hash or QR code.

---

## ✨ Features

- **Hybrid Blockchain Architecture** — Private nodes for institutional issuance, public node for open verification
- **SHA-256 Hashing** — Every credential is uniquely fingerprinted
- **Digital Signatures** — Credentials are cryptographically signed by issuing authority nodes
- **Byzantine Fault Tolerance (BFT) Consensus** — Requires ≥67% node agreement before a block is committed
- **QR Code Integration** — Each issued PDF certificate contains a scannable, blockchain-anchored QR code
- **RESTful API** — Flask-based smart contract simulation for registration, signing, and verification
- **Automated Email Notification** — Degree holders receive their signed PDF certificate via email
- **Public Verification Interface** — Anyone can verify a credential using just its hash

---

## 🏗️ System Architecture

```
[User Registration]
       ↓
[Network Configuration]
       ↓
[Data Hashing (SHA-256)]
       ↓
[Multi-Node BFT Signing]
       ↓
[Degree Generation (PDF + QR)]
       ↓
[Public Node Verification]
```

The network consists of **5 private validator nodes** + **1 public node**, each running as an isolated Docker container with a fixed internal IP on a shared bridge network.

---

## 🛠️ Tech Stack

| Component        | Technology              |
|-----------------|-------------------------|
| Language         | Python 3.9              |
| Containerization | Docker & Docker Compose |
| Web Framework    | Flask                   |
| Hashing          | SHA-256 (hashlib)       |
| Cryptography     | RSA Digital Signatures  |
| PDF Generation   | reportlab / fpdf        |
| QR Codes         | qrcode library          |

---

## 🚀 Getting Started

### Prerequisites

- Docker & Docker Compose installed
- Python 3.9+

### Clone the Repository

```bash
git clone https://github.com/prakash0491/verified-chain-credentials.git
cd verified-chain-credentials
```

### Start All Nodes

```bash
# Start private validator nodes
docker-compose up -d node1 node2 node3 node4 node5

# Start public verification node
docker-compose up -d public
```

### Verify Nodes Are Running

```bash
curl http://localhost:5000/
# Expected: "Blockchain Node Active"
```

---

## 📋 API Endpoints

| Method | Endpoint            | Description                        |
|--------|---------------------|------------------------------------|
| POST   | `/register`         | Register a new credential          |
| POST   | `/sign`             | Sign and commit credential to chain|
| GET    | `/verify/<hash>`    | Verify a credential by its hash    |
| GET    | `/chain`            | View the full blockchain           |

---

## 📊 Performance Metrics

Tested on a VPS with a 6-node Docker network:

| Operation            | Latency  | RAM Usage  |
|----------------------|----------|------------|
| Credential Registration | 2.97 s | ~138 KB   |
| Block Replication    | 0.02 s   | ~0.4 KB    |
| Signature Processing | 0.96 s   | ~166 KB    |
| Byzantine Consensus  | 0.12 s   | ~10 KB     |

CPU usage remained at ~0% across all operations.

---

## 🔐 How Verification Works

1. Institution registers a credential → it gets hashed and stored on-chain
2. BFT consensus is reached across validator nodes
3. A signed PDF with an embedded QR code is generated and emailed
4. Anyone can scan the QR code or visit the public node and enter the hash to verify

---

## ⚠️ Limitations

- Not yet stress-tested at institutional scale
- Role-based access control and full audit trails are planned but not yet implemented
- Frontend is minimal; UX improvements are in progress

---

## 🔭 Future Work

- Zero-knowledge proof integration for privacy-preserving verification
- Federation across multiple universities
- Mobile application support
- Multilingual interface
- Migration to high-performance backend (e.g., Rust)

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
