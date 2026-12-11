# Kurikulum AI Engineering Skala Industri (Tahap 00 – 07)

Kurikulum ini memetakan **seluruh topik di [roadmap.sh/ai-engineer](https://roadmap.sh/ai-engineer)** ([ai-engineer.pdf](../ai-engineer.pdf)), catatan proyek di [AI Engineer.docx](../AI%20Engineer.docx), serta best practice produksi dari praktisi (Chip Huyen, Hamel Husain, Eugene Yan, Andrej Karpathy, Sebastian Raschka, Paul Iusztin, Goku Mohandas, dan DataTalks.Club).

Setiap modul dikerjakan **1 tahap per chat window**, menghasilkan paket nyata di `modules/<NN>-<slug>/` yang bisa diuji dengan `pytest`.

---

## Tahap 00 — Software Foundations for AI Engineering (`00-foundations`)
*(Prasyarat `roadmap.sh`: Backend/Python foundations, JSON, HTTP, testing)*
**Kenapa penting:** Sebelum memanggil LLM, aplikasi AI tetaplah perangkat lunak. Kesalahan konfigurasi `.env`, input tidak tervalidasi, `print()` tanpa level log, serta pemanggilan API tanpa timeout dan retry adalah penyebab utama crash di production.
- **Materi & Implementasi (Berbasis standar Real Python, GeeksforGeeks, Pydantic Docs, 12-Factor App, HTTPX, Tenacity):**
  - Data contracts & validasi tipe dengan **Pydantic** (`BaseModel`, `Field`, `ConfigDict(extra="forbid")`).
  - Konfigurasi aplikasi 12-Factor App & proteksi key dengan **`pydantic-settings`** (`BaseSettings`, `SecretStr`).
  - Logging standar Python (`logging.getLogger`, levels, `StreamHandler`, `Formatter`) sebagai pengganti `print()`.
  - Async HTTP client & pola retry industri (**`httpx.AsyncClient`** + **`tenacity`** exponential backoff with jitter, hanya retry error sementara `429`/`5xx`/timeout).
  - Automated testing dengan **`pytest`** + `pytest-asyncio` + `httpx.MockTransport`.
- **Target Latihan:** Validasi schema `ChatMessage`, membaca konfigurasi dengan prefix env, dan menjalankan batch async request dengan batas konkurensi (`asyncio.Semaphore`).

---

## Tahap 01 — LLM Internals, Sampling Controls & Inference Economics (`01-llm-internals`)
*(Cakupan `roadmap.sh`: Introduction, AI vs ML Engineer, Pre-trained vs Open Source Models, Ollama/HF, Tokenization, Sampling)*
**Kenapa penting:** Engineer yang tidak paham tokenisasi, KV-cache, sampling parameters, dan memory bandwidth akan membakar budget API atau mengalami OOM di GPU produksi.
- **Materi & Implementasi:**
  - Peran **AI Engineer vs ML Engineer vs AI Researcher**, serta fase *Pre-training vs Post-training vs Inference*.
  - BPE tokenization dari nol (inspirasi Karpathy / `tiktoken`) & efek bahasa Indonesia terhadap rasio token-per-kata.
  - Transformer & self-attention secara mekanis (inspirasi Raschka `LLMs-from-scratch` & Umar Jamil).
  - Kontrol generasi teks: **Temperature, Top-K, Top-P, Frequency/Presence Penalties, Stop Sequences**, dan *context window*.
  - Ekosistem model (**Open vs Closed Source**: OpenAI, Claude, Gemini, Llama, Qwen, Gemma, Mistral; Hugging Face Hub & Ollama), KV-cache memory formula, TTFT vs TPOT, quantization (FP16/INT8/4-bit), dan estimasi VRAM untuk GPU 8 GB.
- **Target Latihan:** Mini BPE tokenizer, kalkulator estimasi VRAM/KV-cache/biaya API, dan eksperimen sampling/benchmark lokal di Ollama.

---

## Tahap 02 — Production LLM Gateway, Prompt Engineering & AI Safety (`02-production-gateway`)
*(Cakupan `roadmap.sh`: Prompt Engineering, OpenAI/Provider APIs, Structured Outputs, AI Safety & Ethics)*
**Kenapa penting:** Di perusahaan, aplikasi tidak boleh memanggil satu SDK vendor secara telanjang tanpa teknik prompting teruji, fallback, validation schema, dan pertahanan prompt injection.
- **Materi & Implementasi:**
  - **Prompt Engineering & Versioning:** Zero-shot, Few-shot, Chain-of-Thought (CoT), prompt templating & version control, serta pemisahan tegas *system instructions* dari *untrusted user input*.
  - Unified LLM Gateway (Ollama lokal + cloud API lewat interface seragam) & fallback routing.
  - Deterministic structured outputs ala `Instructor` (Pydantic validation + auto-repair retry loop).
  - **AI Safety & Ethics:** Prompt injection & jailbreak defense, PII redaction, Content Moderation API, **end-user ID tracking** untuk audit/abuse mitigation, adversarial testing, serta bias & fairness checks.
- **Target Latihan:** Prompt template registry + structured extractor dengan repair loop + middleware PII & prompt-injection guard.

---

## Tahap 03 — Embeddings, Vector DBs, Multimodal & Enterprise RAG (`03-enterprise-rag`)
*(Cakupan `roadmap.sh`: Embeddings, Vector Databases, RAG & Implementation, Multimodal Document Understanding)*
**Kenapa penting:** RAG tutorial ("split per 500 karakter + cosine similarity") hancur saat menghadapi PDF tabel/gambar, akronim internal perusahaan, atau kebutuhan isolasi akses antar divisi/tenant.
- **Materi & Implementasi:**
  - **Embeddings & Use Cases:** Semantic search, text classification, clustering, anomaly detection (Sentence Transformers & Embedding APIs).
  - **Vector Databases:** Perbandingan produksi (Qdrant, FAISS, pgvector/Supabase, Chroma, Pinecone, LanceDB), indexing (HNSW vs Flat), dan metadata filtering multi-tenant.
  - **Multimodal Parsing & Chunking:** Ekstraksi dokumen kompleks (tabel, multi-kolom, Vision/VLM parsing untuk gambar/diagram di PDF) dan layout-aware chunking.
  - **Hybrid Retrieval & Reranking:** Dense vector + Sparse BM25 digabung dengan **Reciprocal Rank Fusion (RRF)**, query transformation, cross-encoder reranking, context compaction, dan wajib sitasi (*citation grounding*).
- **Target Latihan:** Klasifikasi berbasis embedding, hybrid retriever (BM25 + dense + RRF) di vector store lokal, dan citation verifier.

---

## Tahap 04 — Systematic Evals, Observability & LLMOps (`04-evals-observability`)
*(Cakupan `roadmap.sh`: Testing Prompts, Evals, Monitoring Cost/Latency, Streaming & Operations)*
**Kenapa penting:** Mengubah prompt atau model tanpa eval otomatis sama dengan deploy kode tanpa unit test ("vibe checking").
- **Materi & Implementasi:**
  - Error analysis & pembuatan Golden Evaluation Dataset (metodologi Hamel Husain & Eugene Yan).
  - Deterministic retrieval evals (`Recall@k`, `Precision@k`, `MRR`, `NDCG`).
  - Generation evals: faithfulness, groundedness, dan calibrated *LLM-as-a-Judge* (alat referensi: DeepEval / RAGAS / Promptfoo).
  - OpenTelemetry tracing (span per step: retrieval, rerank, LLM call, guardrail) + cost/latency telemetry & prompt regression CI gate.
- **Target Latihan:** Membangun eval harness yang menjalankan pipeline RAG di atas golden dataset dan gagal di CI bila skor turun di bawah threshold.

---

## Tahap 05 — Stateful AI Agents, Memory, MCP & Multimodal Tools (`05-stateful-agents`)
*(Cakupan `roadmap.sh`: AI Agents, ReAct, Tools/Actions, Memory, MCP, Multimodal AI)*
**Kenapa penting:** Agent berbasis loop `while True` tanpa batas state, checkpoint, dan izin eksekusi bisa menguras biaya atau menjalankan aksi berbahaya di sistem perusahaan.
- **Materi & Implementasi:**
  - Pola Agent Loop (*Perception → Reason/Plan → Act → Observe*), ReAct vs Plan-and-Execute.
  - Stateful graph execution (inspirasi `LangGraph`): typed state, conditional edges, max-step guard, cycle detection, dan SQLite/Postgres checkpointing.
  - Human-in-the-loop (approval gate untuk tool berisiko tinggi), sandboxing tool (web search, DB query, code REPL), serta short-term, long-term, episodic/semantic memory.
  - Implementasi server/client **Model Context Protocol (MCP)** + **Multimodal Tools** (Vision understanding & Audio Speech-to-Text / Text-to-Speech).
- **Target Latihan:** Multi-step agent berbasis state graph dengan checkpoint resume, approval gate, dan custom MCP tool server.

---

## Tahap 06 — Medallion Data Pipeline & Local Open-Weight Fine-Tuning (`06-medallion-finetuning`)
**Kenapa penting:** Menggabungkan proyek #2 dan #3 dari `AI Engineer.docx`: data kotor menghasilkan model/RAG buruk, dan perusahaan sering butuh model khusus domain yang hemat biaya & privat.
- **Materi & Implementasi:**
  - **Medallion Architecture (Bronze → Silver → Gold):** ingestion data mentah, deduplication & PII/quality filtering, pembentukan Gold dataset (format ChatML/ShareGPT & preference pairs DPO).
  - Kapan memilih RAG vs Fine-Tuning vs keduanya.
  - Parameter-Efficient Fine-Tuning (**LoRA / QLoRA** 4-bit) untuk model open-weight (mis. Qwen/Gemma/Llama/DeepSeek) yang disesuaikan untuk GPU 8 GB VRAM (atau Colab).
  - Evaluasi model hasil fine-tune vs baseline & export/serving via Ollama / vLLM.
- **Target Latihan:** Pipeline Bronze→Silver→Gold dengan data quality checks + script training & evaluasi QLoRA pada dataset domain spesifik.

---

## Tahap 07 — Cloud Deployment, Terraform IaC & Enterprise Capstone (`07-cloud-iac-capstone`)
**Kenapa penting:** Proyek hanya bernilai di dunia kerja jika bisa di-deploy, diotomasi infrastrukturnya, diamankan, dan diuji bebannya.
- **Materi & Implementasi:**
  - FastAPI production service (SSE streaming, health checks `/healthz` & `/readyz`, graceful shutdown, rate limiting).
  - Multi-stage Dockerfile + `docker-compose` stack (API + Vector DB + Observability).
  - **Terraform IaC** (Proyek #1 `AI Engineer.docx`): provisioning cloud resources (storage, container/registry, secrets, inference endpoint) dengan struktur modular (`variables.tf`, `main.tf`, `outputs.tf`).
  - CI/CD GitHub Actions (lint, unit test, eval gate, container build) + load testing latency/throughput.
  - **Capstone End-to-End:** Conversational AI Analytics & Enterprise Knowledge Assistant di atas data Gold layer.
- **Target Latihan:** Menyusun layanan FastAPI + Docker + modul Terraform valid (`terraform validate`) + skenario load test & capstone demo.

---

## Pemetaan Penuh `roadmap.sh/ai-engineer` → Monorepo

| Topik di `roadmap.sh/ai-engineer` | Masuk di Tahap |
| :--- | :--- |
| Pre-requisites (Backend/Python, HTTP, JSON, Testing) | **Tahap 00** (`00-foundations`) |
| Introduction, AI vs ML Engineer, Pre-trained vs Open Source, Tokenization, Temperature/Top-K/Top-P, Ollama/HF | **Tahap 01** (`01-llm-internals`) |
| Prompt Engineering (Zero/Few-shot, CoT), Provider APIs, Structured Outputs, AI Safety & Ethics (Injection, Moderation, End-user ID, Bias) | **Tahap 02** (`02-production-gateway`) |
| Embeddings (Search, Classification, Anomaly), Vector Databases (Qdrant/FAISS/pgvector), RAG, Multimodal Document Parsing | **Tahap 03** (`03-enterprise-rag`) |
| Evals, Testing Prompts, Tracing, Cost & Latency Monitoring | **Tahap 04** (`04-evals-observability`) |
| AI Agents (Agent Loop, ReAct, Tools, Memory), Model Context Protocol (MCP), Multimodal Vision/Audio | **Tahap 05** (`05-stateful-agents`) |
| Fine-tuning vs RAG/Prompting, Open-weight Fine-Tuning & Serving (Ollama/vLLM) | **Tahap 06** (`06-medallion-finetuning`) |
| Production Integration, Streaming UX, Cloud IaC (Terraform), AI Coding Tools & Capstone | **Tahap 07** (`07-cloud-iac-capstone`) |

