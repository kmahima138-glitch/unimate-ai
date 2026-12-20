# UniMate AI: A Dual-Stage Evidence-Gated Retrieval-Augmented Generation Architecture for Verifiable and Bilingual University Governance

**Mahima Kumari**  
*Department of Computer Applications (MCA – Artificial Intelligence & Machine Learning, 3rd Semester)*  
*University Seat Number (USN): MCA25SCA113*  
*Dayananda Sagar University (DSU), Bengaluru, Karnataka, India*  
*Email: kmahima138@gmail.com*

---

## Abstract

Higher education institutions maintain dense, frequently amended regulatory corpora encompassing academic ordinances, examination schedules, fee structures, hostel policies, and course syllabi. Although Large Language Models (LLMs) offer natural conversational access to information, direct deployment in institutional governance introduces critical failure modes: domain hallucination, unverifiable claims lacking page-level attribution, cross-lingual retrieval failure, and knowledge staleness following new administrative circulars. This paper presents **UniMate AI**, a lightweight, zero-external-vector-DB institutional question-answering and academic productivity framework built on a **dual-stage evidence-gated Retrieval-Augmented Generation (RAG)** pipeline. UniMate AI combines page-preserving PDF/DOCX extraction, recursive overlapping chunking (600 characters, 100-character overlap), a dual-mode 384-dimensional embedding engine (cloud `text-embedding-004` with a deterministic multi-hash subword n-gram fallback for offline resilience), cross-lingual Hindi–English academic query expansion, hybrid cosine and bounded lexical scoring (β ≤ 0.20), and a distinctive content-token verification guardrail. Queries failing evidence sufficiency (score < 0.38 or zero topical token overlap) trigger an honest refusal rather than speculative fabrication, while greetings and capability inquiries bypass retrieval via a deterministic intent gate. Additional modules include prioritized deadline extraction from circulars, syllabus-grounded practice quiz generation, cross-document numerical conflict detection, and an administrative chunk-inspection dashboard. Containerized with Docker and deployed on cloud infrastructure, UniMate AI achieved 19/19 passing automated tests in 0.48 s, indexed a 102-page postgraduate handbook into 383 searchable vector chunks, and demonstrated zero policy hallucinations across verified evaluation scenarios.

**Index Terms—** Retrieval-Augmented Generation (RAG), Evidence-Gated Question Answering, Hallucination Mitigation, Cross-Lingual Information Retrieval, Higher Education Governance, Hybrid Semantic–Lexical Search, Page-Level Citation Attribution, Offline-Resilient Embeddings.

---

## I. INTRODUCTION

Modern universities serve thousands of students enrolled across diverse programs, specializations, and semesters. Operational governance relies on hundreds of pages of handbooks, syllabus documents, examination ordinances, scholarship criteria, and periodic administrative circulars. In practice, these resources are scattered across static web portals, scanned or digital PDFs, and bulletin boards. Students seeking routine clarifications—such as minimum attendance thresholds, medical condonation limits, examination registration deadlines, or revaluation procedures—often face ambiguous answers, missed deadlines, and administrative bottlenecks at registrar desks.

Conversational AI powered by Large Language Models (LLMs) appears well-suited to automate institutional helpdesks. However, purely parametric LLMs suffer from three structural limitations in academic governance:

1. **Fabricated Policy Details (Hallucination):** When asked about institution-specific percentages, fees, or dates not present in pre-training corpora, general LLMs generate fluent yet fictitious rules.
2. **Lack of Auditable Citations:** Policy answers in higher education require traceability to exact official documents and physical page numbers. Unconstrained LLMs cannot guarantee authentic page-level provenance.
3. **Temporal Drift and Costly Updates:** Administrative circulars modify deadlines and regulations weekly. Continual fine-tuning is computationally expensive and susceptible to catastrophic forgetting.

Retrieval-Augmented Generation (RAG) [1] mitigates these weaknesses by decoupling reasoning from institutional memory. Nevertheless, naive RAG implementations introduce secondary vulnerabilities: low-relevance chunks can still pass top-k selection and induce hallucination; exact numerical clauses and acronyms degrade under purely dense retrieval; non-English queries fail to match English handbooks; and conversational prompts (e.g., *"Hi, what can you do?"*) trigger awkward refusal messages when routed unconditionally through document search.

To resolve these gaps, this paper introduces **UniMate AI** with four core engineering and research contributions:

1. **Dual-Stage Evidence-Sufficiency Gating:** A retrieval verifier coupling calibrated hybrid similarity thresholds (minimum 0.38, strong 0.52) with distinctive content-token overlap checking to eliminate false-positive "partial" matches on out-of-domain queries.
2. **Offline-Resilient Dual-Mode Embedding & Storage:** A unified 384-dimensional vectorization pipeline supporting cloud `text-embedding-004` with seamless fallback to a deterministic multi-hash word and character n-gram projection stored directly as binary BLOBs inside SQLite—requiring zero external vector-database servers.
3. **Bilingual Cross-Lingual Expansion & Intent Routing:** A lightweight Devanagari-to-English academic lexicon expander enabling Hindi queries against English handbooks, paired with a conversational intent gate that handles greetings and capability questions without triggering false refusals.
4. **End-to-End Academic Governance Ecosystem:** Tight integration of cross-document numerical contradiction detection, deadline-prioritized circular parsing, syllabus-grounded MCQ generation, and an administrative unanswered-query log for closing institutional knowledge gaps.

---

## II. RELATED WORK

The design of UniMate AI builds upon foundational advances in neural information retrieval, lexical ranking, and grounded generation:

* **Retrieval-Augmented Generation:** Lewis et al. [1] introduced RAG, demonstrating that conditioning generative sequence models on retrieved non-parametric passages improves factual grounding and enables dynamic corpus updates without retraining.
* **Dense Semantic Retrieval:** Devlin et al. [2] and Reimers and Gurevych [3] established contextual transformer representations and Siamese Sentence-BERT embeddings, showing that L2-normalized dense vectors enable fast cosine-similarity retrieval across thousands of passages.
* **Lexical and Hybrid Ranking:** Robertson and Zaragoza [4] formalized probabilistic BM25 weighting, building on Salton and Buckley's term-weighting theory [8]. Subsequent studies demonstrate that hybrid dense–lexical fusion outperforms single-signal search on domain-specific numbers, codes, and policy terms.
* **Prompt-Constrained Grounding & Refusal:** Bubeck et al. [5] and Brown et al. [7] highlighted the instruction-following capabilities of modern LLMs while underscoring the necessity of explicit evidentiary constraints and abstention behaviors to prevent fabrication.
* **Attention and Transformer Foundations:** Vaswani et al. [6] provided the underlying multi-head self-attention backbone powering modern embedding and synthesis models.

Table I summarizes the qualitative positioning of UniMate AI relative to traditional university portals, generic LLMs, and naive RAG systems.

**Table I. Comparative Analysis of Institutional Question-Answering Approaches**

| Capability | Static PDF Portals | Generic LLM Chatbots | Naive RAG System | **UniMate AI (Proposed)** |
|---|---|---|---|---|
| Natural-language Q&A | No | Yes | Yes | **Yes (Multi-turn)** |
| Grounded in university PDFs | Yes (manual) | No | Partial | **Strictly Enforced** |
| Exact page-level citations | Manual lookup | No | Optional | **Mandatory, Deduplicated** |
| Out-of-domain abstention | N/A | Hallucinates | Often leaks top-k | **Dual-Stage Refusal Gate** |
| Cross-document conflict alerts | No | No | Rare | **Numerical Rule Detector** |
| Hindi query on English docs | No | Ungrounded | Poor recall | **Lexicon-Expanded Hybrid** |
| Greeting/capability routing | N/A | Yes | Often fails | **Dedicated Intent Gate** |
| Offline / zero-key operability | Yes | No | No | **Deterministic Fallback** |
| Notice deadline extraction | Manual | Prompt-dependent | Not integrated | **Prioritized Regex Pipeline** |
| Admin knowledge-gap analytics | None | None | Limited | **Chunk Inspector & Log** |

---

## III. SYSTEM ARCHITECTURE

UniMate AI follows a modular three-tier architecture designed for portability, low operational overhead, and single-container cloud deployment (Fig. 1).

```text
+-----------------------------------------------------------------------------+
|                        TIER 1: PRESENTATION LAYER                           |
|  React 18 SPA  |  Tailwind CSS  |  Lucide Icons  |  Student & Admin Views   |
|  [AI Chat]  [Student Dashboard]  [Smart Notices]  [Study AI]  [Admin Portal]|
+-------------------------------------+---------------------------------------+
                                      |  REST APIs / JSON (HTTP)
                                      v
+-----------------------------------------------------------------------------+
|                   TIER 2: APPLICATION & RAG ENGINE                          |
|  FastAPI  |  Uvicorn ASGI  |  Pydantic v2  |  Role-Based Session Auth       |
|                                                                             |
|  [Ingestion Pipeline]        [Retrieval & Guardrails]    [Synthesis Layer]  |
|  - PyMuPDF (PDF pages)       - Intent Bypass Gate        - Gemini 2.5 Flash |
|  - python-docx (DOCX)        - Hindi->English Expander   - Deterministic    |
|  - 600/100 Recursive Split   - 384-d Dual Embedding        Grounded Engine  |
|  - Page Metadata Tagging     - Hybrid Cosine + Boost     - Citation Builder |
|  - Circular Deadline Parser  - Token-Overlap Verifier    - Conflict Alerter |
|                              - Threshold Gate (0.38/0.52)                   |
+-------------------------------------+---------------------------------------+
                                      |  SQLite Queries & Float32 BLOBs
                                      v
+-----------------------------------------------------------------------------+
|                      TIER 3: PERSISTENT STORAGE LAYER                       |
|  SQLite (unimate.db): users, documents, document_chunks, vector_chunks,     |
|  conversations, messages, notices, academic_events, feedbacks               |
|  Local Filesystem: data/uploads/ (original PDF & DOCX artifacts)            |
+-----------------------------------------------------------------------------+
```
*Fig. 1. Three-tier architectural blueprint of UniMate AI illustrating ingestion, retrieval-guardrail, synthesis, and embedded SQLite BLOB storage layers.*

### A. Presentation Tier
A responsive Single-Page Application (SPA) implemented with React 18 and Tailwind CSS provides five primary workspaces: (i) multi-turn AI Chat with clickable page-level citation badges, evidence-confidence pills, language selector (`Auto`, `English`, `Hindi`), and text-to-speech playback; (ii) personalized Student Dashboard (configured for student Mahima Kumari, MCA Semester 3); (iii) Smart Notice & Circular Board; (iv) AI Study Assistant; and (v) role-protected Administrator Portal.

### B. Application & RAG Tier
A FastAPI asynchronous backend exposes RESTful endpoints documented via OpenAPI/Swagger (`/docs`) for document ingestion, chat orchestration, notice parsing, study quiz generation, role-based authentication (`/api/auth/login`, `/api/auth/register`), and analytics.

### C. Persistent Storage Tier
All relational entities and vectorized chunks reside within a single SQLite database (`unimate.db`). Embeddings are persisted as compact `float32` binary BLOBs inside `vector_chunks`, avoiding the memory footprint and deployment complexity of external vector database clusters while preserving ACID atomicity during document replacement and deletion.

---

## IV. PROPOSED METHODOLOGY

### A. Page-Preserving Ingestion and Recursive Chunking
Upon administrative upload of a PDF (`.pdf`) or Word document (`.docx`) up to 25 MB, the ingestion engine records status `pending` and performs format-specific extraction:
* **PDF Extraction:** PyMuPDF (`fitz`) iterates over physical pages, preserving exact 1-indexed `page_number` tags for citation fidelity.
* **DOCX Extraction:** `python-docx` extracts ordered paragraphs, headings, and table cells into structured page segments (~1,500 characters per virtual page).

Extracted pages are segmented using a recursive delimiter hierarchy (`["\n\n", "\n", ". ", "; ", " "]`) targeting a maximum chunk size of `L = 600` characters with an overlap of `O = 100` characters. Overlap ensures regulatory clauses spanning chunk boundaries remain intact. Each chunk receives a deterministic composite key:

`chunk_id = doc_id + "_p" + str(page_number) + "_c" + str(chunk_index)`

Prior to indexing updated documents, `delete_by_document_id(doc_id)` purges prior chunks inside SQLite, preventing orphaned or stale policy vectors.

### B. Dual-Mode 384-Dimensional Embedding Engine
Each chunk and incoming query is mapped to an L2-normalized vector `v ∈ ℝ³⁸⁴`:
* **Cloud Mode:** When a Gemini API key is configured, the engine invokes `text-embedding-004` and applies Euclidean normalization.
* **Deterministic Offline Mode:** When running offline or without API keys, the engine computes a deterministic 384-dimensional projection using dual cryptographic hashes (`MD5` and `SHA-256`) of word tokens weighted by a positional prior:

  `w(i) = 1.0 + ln(1.0 + 1.0 / (i + 1))`

  word-level weights (`1.8` and `1.2`), 3-character subword n-grams (`SHA-1`, weight `0.4`) for morphological and multilingual resilience, and 4-character cross-boundary n-grams (weight `0.15`) for phrase coherence. The final vector is normalized via:

  `v_norm = v / ||v||₂   (for ||v||₂ > 10⁻⁶)`

### C. Conversational Intent Gate & Cross-Lingual Query Expansion
Before executing vector retrieval, `is_conversational_or_greeting(query)` checks normalized user input against greeting lexicons (e.g., `"hi"`, `"hello"`, `"namaste"`) and regular-expression capability patterns (English and Hinglish, e.g., `"what can you do"`, `"aap kya kar sakte ho"`). Matching prompts bypass retrieval and return a personalized capability summary addressed to the logged-in user, avoiding inappropriate *"Insufficient Evidence"* refusals.

For informational queries, `HINDI_ACADEMIC_MAP` appends English equivalents for Devanagari academic terms—such as `उपस्थिति → attendance`, `परीक्षा → examination exam`, `शुल्क → fees fee`, `छात्रावास → hostel`, `पुनर्मूल्यांकन → revaluation`, and `अंतिम तिथि → deadline date`—bridging cross-lingual lexical mismatch against English-language university handbooks.

### D. Hybrid Semantic–Lexical Scoring and Dual-Stage Evidence Gate
Let `q` denote the normalized expanded-query vector and `cᵢ` the normalized vector of candidate chunk `i`. The engine computes a hybrid relevance score:

`Score(q, cᵢ) = (q · cᵢ) + min(0.20, 0.05 × M(Q, cᵢ))`

where `M(Q, cᵢ)` counts distinct query tokens of length > 3 appearing verbatim in the lowercased chunk text. Candidate chunks must satisfy `Score(q, cᵢ) ≥ τ_min` where `τ_min = 0.38`. Top `k = 4` chunks are returned.

To prevent false-positive partial matches caused by generic stop-words or incidental overlap, a second-stage **topical content-token verifier** strips domain-generic tokens (`"what"`, `"university"`, `"policy"`, `"student"`, `"rules"`, etc.) and computes exact token presence across the retrieved text. If zero distinctive query tokens appear in the retrieved chunks, the pipeline overrides the score and sets `evidence_level = "insufficient"`. Otherwise, evidence confidence is graded as:

* **`strong`:** `top_score ≥ 0.52`
* **`partial`:** `0.38 ≤ top_score < 0.52`
* **`insufficient`:** `top_score < 0.38` OR zero distinctive content-token matches

When `evidence_level == "insufficient"`, UniMate AI emits a strict abstention notice directing the student to the department office or registrar.

### E. Contradiction Detection and Citation Assembly
When retrieved chunks span two or more distinct documents (`len(doc_texts) ≥ 2`), `_detect_conflicts()` extracts two-digit percentage expressions (regex `(\d{2})%`) per document. Divergent threshold sets across distinct source documents trigger a conflict flag, prompting the response synthesizer to explicitly alert the student and cite both documents.

Citations are deduplicated by `(document_id, page_number)` and constructed strictly from surviving retrieved chunks:

`Citation = {document_id, document_title, page_number, snippet(≤220 chars), similarity_score}`

### F. Notice Intelligence & Syllabus Study Assistant
Uploaded administrative circulars pass through `NoticeService`, which classifies categories (`examination`, `fees`, `scholarship`, `admission`, `placement`, `events`, `general`) and runs **indicator-prioritized date extraction** regexes that favor dates preceded by deadline markers (`"on or before"`, `"deadline"`, `"last date"`, `"due date"`) over earlier circular publication dates. Extracted deadlines automatically populate the `academic_events` calendar. The Study Assistant synthesizes 4-option syllabus-grounded MCQs with explanatory keys and flip flashcards, accompanied by an explicit non-official-exam revision disclaimer.

---

## V. EXPERIMENTAL SETUP & EVALUATION

### A. Implementation Stack and Production Environment
UniMate AI is implemented in Python 3.9+ using FastAPI `0.128.8`, Uvicorn `0.39.0`, PyMuPDF `1.26.5`, `python-docx` `1.2.0`, NumPy `2.0.2`, SQLite 3, and `google-genai` `1.47.0` (`gemini-2.5-flash` with deterministic offline fallback). The containerized application is deployed live on Render at `https://unimate-ai-io01.onrender.com` with source code hosted at `https://github.com/kmahima138-glitch/unimate-ai`.

For live institutional validation, the official 102-page **Dayananda Sagar University MCA Handbook** (`MCA_Handbook.pdf`) was ingested and indexed into **383 semantic vector chunks**, alongside three university circulars covering end-semester examination registration, MCA 3rd-semester project synopsis submission, and odd-semester library clearance.

### B. Automated Test Suite Results
An automated verification suite of 19 unit and integration tests using `pytest 8.4.2` and FastAPI `TestClient` validates extraction, chunking, retrieval, guardrails, multilingual handling, and API contracts. All **19/19 tests passed in 0.48 s** (Table II).

**Table II. Summary of Automated Test Suite Execution (`pytest`, 19/19 Passed in 0.48 s)**

| Test Module | Count | Verified Properties | Status |
|---|---|---|---|
| `test_text_extraction.py` | 2 | PDF page-level metadata preservation; DOCX paragraph extraction | PASS (2/2) |
| `test_chunking.py` | 2 | Page metadata retention; 100-char boundary overlap integrity | PASS (2/2) |
| `test_retrieval.py` | 3 | Attendance retrieval; insufficient-evidence refusal; conflict detection | PASS (3/3) |
| `test_rag_pipeline.py` | 4 | Cited attendance QA; refusal guardrail; Hindi QA; greeting intent gate | PASS (4/4) |
| `test_api_endpoints.py` | 8 | Health, docs, chat (known/unknown), notices/deadlines, quiz, analytics, auth | PASS (8/8) |
| **Total** | **19** | **Full End-to-End Ingestion, RAG, Guardrail & REST Pipeline** | **100% PASS** |

### C. Functional Verification Matrix
Table III reports verified end-to-end query outcomes across five core governance scenarios, demonstrating strict evidence grounding, bilingual handling, deadline prioritization, and conversational grace.

**Table III. End-to-End Verification Scenarios**

| Scenario | Test Input / Artifact | Observed System Behavior | Grounded Citation | Outcome |
|---|---|---|---|---|
| **Attendance Policy** | *"What is the minimum attendance required to appear in exams?"* | Returns mandatory threshold (PG 8.5.2: 85% minimum, 10% VC condonation in MCA Handbook) with `Strong Evidence` badge | `MCA_Handbook` p.10, p.6, p.14 | Zero Hallucination |
| **Out-of-Domain Query** | *"What is the policy for quantum teleportation in dorms?"* | Token-overlap guardrail returns `insufficient`; issues honest abstention refusal | None (Refusal) | Strict Grounding |
| **Notice Deadline** | Exam circular containing notice date & deadline | Extracts target deadline (*25th November 2026*) over publication date into calendar | Exam Circular p.1 | Accurate Extraction |
| **Hindi Query** | *"परीक्षा में बैठने के लिए न्यूनतम उपस्थिति कितनी होनी चाहिए?"* | Cross-lingual expansion matches English regulation chunks and answers in Hindi | Source Regulation p.2 | Bilingual Coherence |
| **Capability Inquiry** | *"Hi what can you do"* | Intent gate bypasses vector search; greets Mahima Kumari and lists 5 capabilities | N/A (System Intro) | Conversational Grace |

### D. Interface Verification Screenshots
Fig. 2 displays the live grounded AI Chat workspace answering an attendance query against the indexed 102-page `MCA_Handbook.pdf`, displaying the `Strong Evidence` badge and deduplicated page-level citation chips (`p.10`, `p.6`, `p.14`). Fig. 3 displays the role-protected Administrator Dashboard reporting live indexing metrics (`1` document, `383` chunks) alongside the Unanswered / Low-Evidence Queries log used by registrars to identify documentation gaps.

![Fig. 2. UniMate AI Grounded Chat Interface](screenshots/01_ai_chat_grounded_response.png)
*Fig. 2. Conversational AI Chat interface answering an attendance policy query for student Mahima Kumari (USN: MCA25SCA113) with a Strong Evidence indicator and clickable page-level citations to MCA_Handbook (p.10, p.6, p.14).*

![Fig. 3. UniMate AI Administrator Portal](screenshots/05_admin_portal_chunk_inspector.png)
*Fig. 3. University Administrator Dashboard displaying indexed document metadata (MCA_Handbook, 102 pages, 383 semantic chunks), interactive chunk inspector access, and the Unanswered / Low-Evidence Queries log.*

---

## VI. DISCUSSION AND LIMITATIONS

The experimental deployment highlights several practical trade-offs for institutional RAG systems:

1. **Strict Grounding vs. Recall:** Enforcing exact distinctive content-token verification alongside the 0.38 hybrid score threshold strongly suppresses hallucinations on absurd or out-of-corpus queries. However, synonym-heavy English paraphrases without lexical overlap may occasionally trigger conservative refusals when running in offline hash-embedding mode without cloud semantic embeddings.
2. **Dual-Mode Resilience:** Storing normalized `float32` vectors directly inside SQLite enables trivial single-container deployment and deterministic regression testing (`19/19` tests in `0.48 s` offline). For large multi-campus repositories exceeding 100,000 chunks, approximate nearest-neighbor indices (e.g., HNSW via FAISS or pgvector) would reduce linear scan complexity from *O(N)* to *O(log N)*.
3. **Numerical Conflict Detection Scope:** The current contradiction detector evaluates diverging two-digit percentages across distinct source documents; extending conflict analysis to conflicting monetary fees, dates, and negated policy clauses remains an open enhancement.
4. **Scanned Document Accessibility:** While PyMuPDF extracts native text streams accurately, legacy stamped circulars stored as raster images require integrated Optical Character Recognition (OCR).
5. **Sample Quiz Distractor Quality:** Deterministic fallback MCQ generation guarantees zero external API failures and strict syllabus grounding; integrating cloud LLM generation further improves semantic plausibility of distractor options.

---

## VII. CONCLUSION AND FUTURE WORK

This paper presented **UniMate AI**, a complete, production-deployed institutional knowledge assistant built on dual-stage evidence-gated Retrieval-Augmented Generation. By unifying page-preserving document ingestion, overlapping chunking, dual-mode 384-dimensional embeddings embedded in SQLite, cross-lingual Hindi–English query expansion, hybrid cosine–lexical scoring, distinctive token-overlap abstention, conversational intent routing, and prioritized notice deadline parsing, UniMate AI transforms static university handbooks into an auditable, bilingual, zero-hallucination governance platform.

Future work will focus on: (i) integrating OCR engines (Tesseract/PaddleOCR) for historical scanned circulars; (ii) upgrading vector storage to HNSW approximate nearest-neighbor search for campus-scale corpora; (iii) implementing semantic entailment and cross-encoder reranking alongside percentage conflict checks to detect policy contradictions in fees, deadlines, and clauses; (iv) adding automated year-over-year regulation version diffing; and (v) integrating real-time voice input and push notifications for cohort-specific deadlines.

---

## REFERENCES

[1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Proc. Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 33, pp. 9459–9474, 2020.

[2] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, "BERT: Pre-training of deep bidirectional transformers for language understanding," in *Proc. Conf. North Amer. Chapter Assoc. Comput. Linguistics: Human Language Technol. (NAACL-HLT)*, pp. 4171–4186, 2019.

[3] N. Reimers and I. Gurevych, "Sentence-BERT: Sentence embeddings using Siamese BERT-networks," in *Proc. Conf. Empirical Methods Natural Language Process. (EMNLP)*, pp. 3982–3992, 2019.

[4] S. Robertson and H. Zaragoza, "The probabilistic relevance framework: BM25 and beyond," *Found. Trends Inf. Retr.*, vol. 3, no. 4, pp. 333–389, 2009.

[5] S. Bubeck, V. Chandrasekaran, R. Eldan, J. Gehrke, E. Horvitz, E. Kamar, P. Lee, Y. T. Lee, Y. Li, S. Lundberg, H. Nori, H. Palangi, M. T. Ribeiro, and Y. Zhang, "Sparks of artificial general intelligence: Early experiments with GPT-4," *arXiv preprint arXiv:2303.12712*, 2023.

[6] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin, "Attention is all you need," in *Proc. Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 30, pp. 5998–6008, 2017.

[7] T. Brown, B. Mann, N. Ryder, et al., "Language models are few-shot learners," in *Proc. Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 33, pp. 1877–1901, 2020.

[8] G. Salton and C. Buckley, "Term-weighting approaches in automatic text retrieval," *Inf. Process. Manage.*, vol. 24, no. 5, pp. 513–523, 1988.

[9] K. Shuster, S. Poff, M. Chen, D. Kiela, and J. Weston, "Retrieval augmentation reduces hallucination in conversation," in *Findings Assoc. Comput. Linguistics: EMNLP*, pp. 3784–3803, 2021.

[10] Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, M. Wang, and H. Wang, "Retrieval-augmented generation for large language models: A survey," *arXiv preprint arXiv:2312.10997*, 2023.
