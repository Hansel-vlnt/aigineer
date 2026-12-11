# Referensi Terkurasi (Praktisi Industri & Riset)

Semua materi ajar di repository ini merujuk pada sumber yang pembuatnya benar-benar membangun sistem AI/ML di industri atau riset (bukan konten clickbait).

---

## 1. GitHub Repositories Utama

### Fondasi & LLM Internals
- **[karpathy/nanoGPT](https://github.com/karpathy)** — Andrej Karpathy (Co-founder OpenAI, ex-Director of AI Tesla, Stanford PhD). Referensi utama memahami arsitektur GPT, tokenization, dan training loop dari nol.
- **[rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)** — Sebastian Raschka, PhD (Lead AI Educator Lightning AI, mantan profesor, penulis *Build a Large Language Model (From Scratch)*). Kode PyTorch terstruktur dari tokenisasi sampai fine-tuning.
- **[stanford-cs336/lectures](https://github.com/stanford-cs336/lectures)** & **[stanford-cs336/assignment1-basics](https://github.com/stanford-cs336/assignment1-basics)** — Materi kuliah Stanford CS336 (*Language Modeling from Scratch*) untuk sisi sistem, skala, dan efisiensi training.

### System Design, LLMOps & Production Engineering
- **[chiphuyen/aie-book](https://github.com/chiphuyen/aie-book)** — Chip Huyen (Ex-Netflix, Baidu, pengajar *Designing ML Systems* di Stanford, penulis *AI Engineering*). Acuan utama desain arsitektur AI skala perusahaan, evaluasi, latency/cost, dan data engineering.
- **[decodingai-magazine/llm-twin-course](https://github.com/decodingai-magazine/llm-twin-course)** & **[PacktPublishing/LLM-Engineers-Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** — Paul Iusztin & Maxime Labonne. Mengajarkan arsitektur **FTI (Feature, Training, Inference)** dengan MongoDB, Qdrant, Bytewax, ZenML, Axolotl (SFT/DPO), Opik, dan SageMaker.
- **[mlabonne/llm-course](https://github.com/mlabonne/llm-course)** — Maxime Labonne. Kurikulum terstruktur: LLM Fundamentals, LLM Scientist (fine-tuning/alignment/quantization), dan LLM Engineer (RAG/deployment).
- **[GokuMohandas/Made-With-ML](https://github.com/GokuMohandas/Made-With-ML)** — Goku Mohandas. Standar software engineering & MLOps end-to-end: modular codebase, testing, CI/CD, QLoRA, dan cloud serving.
- **[DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** — DataTalks.Club (didirikan Alexey Grigorev, Principal Data Scientist). Pembelajaran berbasis homework/proyek untuk RAG, hybrid search, evals, dan monitoring.

### RAG, Agents, Fine-Tuning & Official Cookbooks
- **[HandsOnLLM/Hands-On-Large-Language-Models](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models)** — Jay Alammar & Maarten Grootendorst. Companion code untuk pemahaman embeddings, semantic search, klasifikasi, dan fine-tuning.
- **[NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques)** — Implementasi teknik RAG lanjut (hybrid search, reranking, query transform, contextual compression, evaluation).
- **[NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)** — Pola agentic workflows (ReAct, Plan-and-Execute, multi-agent, memory).
- **[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)** — Framework standar untuk agent stateful berbasis graph dengan persistence dan human-in-the-loop.
- **[infiniflow/ragflow](https://github.com/infiniflow/ragflow)** — Referensi arsitektur RAG enterprise untuk dokumen kompleks (tabel, PDF multi-kolom).
- **[mem0ai/mem0](https://github.com/mem0ai/mem0)** — Referensi layer persistent memory (short-term, long-term, entity memory) untuk AI agent.
- **[vllm-project/vllm](https://github.com/vllm-project/vllm)** — Engine serving LLM high-throughput berbasis *PagedAttention* untuk produksi.
- **[ed-donner/agents](https://github.com/ed-donner/agents)** & **[ed-donner/production](https://github.com/ed-donner/production)** — Ed Donner (CTO Nebula.io, ex-MD JPMorgan Chase). Fokus pada agent produksi & MCP.
- **[the-full-stack/ask-fsdl](https://github.com/the-full-stack/ask-fsdl)** — Referensi aplikasi full-stack LLM dari Full Stack Deep Learning.
- **[openai/openai-cookbook](https://github.com/openai/openai-cookbook)**, **[anthropics/courses](https://github.com/anthropics/courses)**, dan **[microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)** — Dokumentasi praktis & pola resmi dari pembuat model.

---

## 2. Channel YouTube & Pembicara dengan Background Nyata

| Channel / Tokoh | Background & Kredibilitas | Topik Terbaik untuk Ditonton |
| :--- | :--- | :--- |
| **Andrej Karpathy** (`@AndrejKarpathy`) | Stanford PhD, Co-founder OpenAI, ex-Director of AI Tesla, Eureka Labs | *Neural Networks: Zero to Hero*, *Let's build GPT: from scratch, in code, spelled out* |
| **Umar Jamil** (`@UmarJamil`) | ML Engineer & researcher (GitHub `hkproj`) | Implementasi PyTorch dari nol: Transformer, LLaMA, attention, distributed training |
| **Aleksa Gordić — The AI Epiphany** (`gordicaleksa`) | Ex-Research/Software Engineer di NVIDIA (Nemotron Pretraining), Google DeepMind, Microsoft | Arsitektur skala besar, Megatron-LM, vLLM, GPU/TPU clusters |
| **AI Engineer** (`@AIEngineer`) | Konferensi resmi *AI Engineer Summit / World's Fair* | Talk praktis **Hamel Husain** (ex-GitHub/Airbnb, LLM Evals), **Eugene Yan** (Senior Applied Scientist Amazon), **Chip Huyen**, **Jason Liu** (Instructor/Pydantic) |
| **Latent Space** (`@LatentSpacePod`) | Dipandu swyx (Shawn Wang) & Alessio Fanelli | Wawancara teknis mendalam dengan pembuat infrastruktur AI, vector DB, dan agent |
| **Stanford Online** | Universitas Stanford | Kuliah **CS25 (*Transformers United*)** dan **CS324 (*Large Language Models*)** |
| **The Full Stack** (`@The_Full_Stack`) | Tim Full Stack Deep Learning (FSDL) | Production LLM engineering, UX, evaluation, LLMOps |
| **DataTalksClub** (`@DataTalksClub`) | Didirikan Alexey Grigorev (Principal Data Scientist) | Workshop & walkthrough *LLM Zoomcamp* dan *MLOps Zoomcamp* |
| **Dave Ebbelaar** | Founder Datalumina, AI Engineer | [Python for AI - Full Beginner Course (5j 15m)](https://www.youtube.com/watch?v=ygXn5nV5qFc), [AI Engineering Full Course - Build and Deploy a Real AI App (3j 10m)](https://www.youtube.com/watch?v=XzjSx7u9mGw) |
| **Rivaan Ranawat** | Software Developer & Systems Educator | *How Claude Code Works (By Building It)* — 19 jam AI Coding Agent dari nol ([youtu.be/3GjE_YAs03s](https://youtu.be/3GjE_YAs03s)) |
| **Lance Martin** (via `freeCodeCamp`) | Software Engineer di LangChain, Stanford PhD | *Learn RAG from Scratch* (~2,5 jam: indexing, HyDE, RAG Fusion, RAPTOR, CRAG) |
| **Sam Witteveen** | Google Developer Expert | *Advanced RAG Series* (BM25 Hybrid Search, Parent Document Retriever, Contextual Compression) |
| **CampusX (Nitish Singh)** & **Krish Naik** | Edukator ML/AI & praktisi | *Self-RAG*, *RAG Evaluation Masterclass* (RAG Triad, DeepEval), *End-to-End Multimodal LLMOps Project* |
| **Cole Medin** & **Alejandro AO** | AI Agent Builders & Engineers | *Context Engineering*, **MCP**, custom minimal agent harness dari nol, LlamaIndex RAG bootcamps |
| **freeCodeCamp.org** | Komunitas edukasi coding open-source | *LangGraph Complete Course* (~3j 10m), *Agentic AI Complete Course* (~24j), *LLM Fine-Tuning* (~12j) |
| **DeepLearning.AI** (`@Deeplearningai`) | Didirikan Andrew Ng | Short courses & webinar terstruktur seputar RAG, evals, dan agents |

---

## 3. Roadmap & Dokumentasi Resmi / Web Tutorial Referensi Developer

- **[roadmap.sh — AI Engineer Roadmap](https://roadmap.sh/ai-engineer)** — Peta kompetensi lengkap AI Engineer modern (LLMs, Prompting, Safety, Embeddings, Vector DBs, RAG, Agents, MCP, Evals, Multimodal) — juga tersimpan lokal di [ai-engineer.pdf](../ai-engineer.pdf).
- **[GeeksforGeeks — Python Tutorials](https://www.geeksforgeeks.org/)** — Penjelasan bertahap konsep Python dasar hingga lanjut (`type hints`, `logging`, `asyncio`, `pytest`).
- **[Real Python](https://realpython.com/)** — Tutorial mendalam & ramah pemula untuk [Pydantic](https://realpython.com/python-pydantic/), [Logging](https://realpython.com/python-logging/), dan [Pytest](https://realpython.com/pytest-python-testing/).
- **[Pydantic Official Docs](https://docs.pydantic.dev/)** — Dokumentasi resmi `BaseModel`, validator, dan `pydantic-settings`.
- **[HTTPX Official Docs](https://www.python-httpx.org/)** — Dokumentasi resmi async HTTP client modern pengganti `requests`.
- **[Tenacity Official Docs](https://tenacity.readthedocs.io/)** — Library standar Python untuk retry + exponential backoff + jitter.
- **[The Twelve-Factor App](https://12factor.net/)** — Prinsip arsitektur aplikasi produksi (Config di environment, Logs sebagai event stream, Disposability).
