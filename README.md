# AIGineer — Road to Enterprise AI Engineering

Monorepo pembelajaran **AI Engineering** step-by-step bergaya **GeeksforGeeks** yang langsung mengimplementasikan **standar produksi & skala perusahaan** (bukan sekadar tutorial wrapper API).

## Cara Kerja Repo Ini
- **1 Chat Window = 1 Tahap Pembelajaran.**
- Materi, bedah arsitektur, dan panduan kode step-by-step ditulis di folder lokal `guides/` (di-ignore oleh `.gitignore` supaya tidak ter-push ke GitHub).
- **Anda mengetik dan membangun sendiri** kode, test, dan latihan di folder `modules/<NN>-<slug>/` agar benar-benar paham dan ingat setiap fungsinya.
- Hanya kode buatan Anda sendiri + dokumentasi kurikulum yang masuk ke commit GitHub.

---

## Peta Monorepo

```text
aigineer/
├── README.md                  # Peta utama & status progres
├── pyproject.toml             # Konfigurasi uv workspace & linter/pytest global
├── .env.example               # Template environment & API/Ollama config
├── .gitignore                 # Meng-ignore guides/, .venv/, .env, model weights
├── guides/                    # (Gitignored) Panduan lokal step-by-step per modul
├── docs/
│   ├── CURRICULUM.md          # Silabus 8 modul skala industri (00-07)
│   ├── RESOURCES.md           # Referensi GitHub & YouTube praktisi terkurasi
│   └── HANDOFF_GUIDE.md       # SOP untuk melanjutkan di chat window berikutnya
└── modules/                   # Kode buatan Anda sendiri per tahap pembelajaran
```

---

## Status Progres Belajar (1 Chat Window = 1 Tahap)

| Tahap | Modul | Fokus Skala Perusahaan | Status |
| :--- | :--- | :--- | :--- |
| **00** | `00-foundations` | 12-Factor config (`pydantic-settings`), JSON structured logging + correlation ID, async retry + jitter + rate-limit (`httpx`), strict Pydantic v2 boundaries | `IN PROGRESS` |
| **01** | `01-llm-internals` | BPE tokenization, attention & KV-cache mechanics, token/latency/VRAM budgeting | `PENDING` |
| **02** | `02-production-gateway` | Multi-provider LLM gateway, Instructor-style structured outputs, circuit breaker, prompt injection & PII guardrails | `PENDING` |
| **03** | `03-enterprise-rag` | Parsing dokumen kompleks, hybrid search (dense + BM25), RRF, cross-encoder reranking, multi-tenant vector DB | `PENDING` |
| **04** | `04-evals-observability` | Golden dataset, `Precision@k`/`MRR`, LLM-as-a-judge, OpenTelemetry tracing, prompt regression CI | `PENDING` |
| **05** | `05-stateful-agents` | Tool calling aman, cyclic graph (`LangGraph` pattern), checkpointing, human-in-the-loop, persistent memory, MCP | `PENDING` |
| **06** | `06-medallion-finetuning` | Pipeline data Bronze/Silver/Gold, kurasi dataset SFT/DPO, QLoRA fine-tuning open-weight LLM, serving Ollama/vLLM | `PENDING` |
| **07** | `07-cloud-iac-capstone` | Docker multi-stage, Terraform cloud IaC, CI/CD, load testing, conversational analytics dashboard | `PENDING` |

---

## Setup Lingkungan Lokal

Prasyarat yang sudah diverifikasi di mesin ini:
- **Python** `>=3.12` (terdeteksi `3.14.7`) + **`uv`** (`uv sync` untuk membuat `.venv` otomatis)
- **Docker** & **Ollama**
- **Hardware:** 32 GB RAM & NVIDIA GeForce RTX 5060 Laptop GPU (~8 GB VRAM)

```powershell
# 1. Salin template env
Copy-Item .env.example .env

# 2. Install dependency workspace
uv sync

# 3. Mulai belajar dari panduan lokal Tahap 00:
# Buka guides/00-foundations.md
```
