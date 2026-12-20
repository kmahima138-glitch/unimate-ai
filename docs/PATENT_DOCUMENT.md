# PATENT SPECIFICATION DOCUMENT

**FORM 2 — COMPLETE SPECIFICATION**  
*(Prepared in accordance with The Patents Act, 1970 (39 of 1970) & The Patents Rules, 2003 — India / PCT-Aligned Structure)*

> *Note: This document is a technical patent specification draft prepared for academic submission and patent-attorney review prior to formal filing with the Indian Patent Office (IPO).*

---

## TITLE OF THE INVENTION

**SYSTEM AND METHOD FOR DUAL-STAGE EVIDENCE-GATED, CROSS-LINGUAL, AND OFFLINE-RESILIENT RETRIEVAL-AUGMENTED INSTITUTIONAL KNOWLEDGE GOVERNANCE WITH AUTOMATED DEADLINE EXTRACTION**

---

## APPLICANT(S) AND INVENTOR(S)

* **Name of Inventor / Applicant:** Mahima Kumari
* **Academic Identifier (USN):** MCA25SCA113
* **Program & Semester:** Master of Computer Applications (MCA – AI/ML), 3rd Semester
* **Department:** Department of Computer Applications
* **Institution / Address:** Dayananda Sagar University (DSU), Bengaluru, Karnataka, India
* **Nationality:** Indian
* **Contact Email:** kmahima138@gmail.com

---

## 1. FIELD OF THE INVENTION

The present invention relates generally to artificial intelligence, natural language processing (NLP), and information retrieval systems. More particularly, the invention relates to a computer-implemented system and method for **grounded, auditable, bilingual institutional question answering and automated circular deadline governance** utilizing a dual-stage evidence-sufficiency gate, an offline-resilient dual-mode dense embedding engine backed by embedded relational binary vector storage, cross-document numerical contradiction detection, conversational intent bypass routing, and page-level citation attribution.

---

## 2. BACKGROUND OF THE INVENTION AND PRIOR ART

Higher education institutions, regulatory bodies, and enterprise campuses continuously publish authoritative policy documents—such as academic handbooks, examination ordinances, fee circulars, hostel guidelines, and syllabi—in unstructured portable document format (PDF) and word-processing (DOCX) files. Existing automated information-access systems exhibit several critical technical shortcomings:

1. **Unconstrained Generative Hallucination:** Conventional Large Language Model (LLM) chatbots generate probabilistic text from parametric memory. When queried regarding institution-specific rules (e.g., attendance percentages, condonation limits, fee deadlines), such systems fabricate plausible but legally incorrect policies.
2. **Inadequate Thresholding in Standard RAG Systems:** Conventional Retrieval-Augmented Generation (RAG) pipelines pass the top-*k* vector matches unconditionally—or rely solely on a single cosine-similarity threshold—allowing generic stop-words or tangential phrases to trigger erroneous "partial" answers to out-of-domain queries.
3. **Lack of Page-Level Verifiability and Stale Vector Artifacts:** Prior indexing systems often concatenate documents before splitting, erasing physical page boundaries and making exact page-number citations impossible, while document updates leave orphaned vectors causing contradictory responses.
4. **External Infrastructure Dependency and Key Fragility:** Standard RAG architectures mandate dedicated external vector database clusters (e.g., distributed ANN servers) and paid cloud embedding/generation APIs, causing complete service failure in air-gapped, low-budget, or zero-API-key institutional deployments.
5. **Cross-Lingual Vocabulary Mismatch:** Regional-language queries (e.g., Devanagari Hindi) fail to retrieve relevant English-language policy documents under standard lexical or English-centric embedding retrieval.
6. **Erroneous Refusal of Conversational Prompts:** Strictly gated RAG pipelines route greetings and capability queries (e.g., *"Hi, what can you do?"*) into document retrieval, erroneously issuing *"insufficient evidence"* refusals.
7. **Unstructured Circular Deadline Ambiguity:** Naive date-extraction regexes capture the earliest date in a circular—typically the publication or notice date—rather than the true student-actionable submission deadline.
8. **Silent Policy Contradictions:** When multiple institutional documents coexist (e.g., an updated circular and an older handbook), prior systems rarely detect or disclose conflicting numerical thresholds across distinct source documents.

Accordingly, there exists an acute technical need for a unified, self-contained, auditable, and bilingual institutional RAG system that eliminates these deficiencies simultaneously.

---

## 3. OBJECTS OF THE INVENTION

The principal objects of the present invention are:

1. To provide a **dual-stage evidence-sufficiency gate** combining hybrid semantic–lexical similarity scoring with distinctive content-token verification to autonomously abstain from ungrounded answer synthesis.
2. To provide a **page-preserving, atomic ingestion pipeline** retaining physical 1-indexed page numbers across overlapping recursive chunks while purging stale vectors upon document replacement.
3. To provide a **dual-mode 384-dimensional embedding engine** supporting cloud neural embeddings with seamless deterministic fallback to a multi-hash word and subword n-gram projection stored as float32 binary BLOBs inside an embedded relational database (SQLite), requiring zero external vector-database infrastructure.
4. To provide a **conversational intent bypass router** identifying greetings and capability inquiries across English and transliterated Hindi (Hinglish) so such prompts bypass document search and return personalized capability summaries.
5. To provide a **cross-lingual academic query expander** translating domain-specific Devanagari keywords into English equivalents prior to embedding and hybrid retrieval.
6. To provide a **cross-document numerical contradiction detector** identifying diverging numerical policy thresholds (such as percentage rules) across multiple retrieved source documents and alerting users with dual citations.
7. To provide an **indicator-prioritized circular deadline extraction module** that distinguishes actionable deadlines from circular issue dates and registers structured calendar events automatically.
8. To provide an **unanswered/low-evidence query gap log** and syllabus-grounded practice assessment generator for institutional governance and academic revision.

---

## 4. SUMMARY OF THE INVENTION

The present invention provides a computer-implemented system and method (**UniMate AI**) comprising:

* A **Document Ingestion & Atomic Storage Subsystem** configured to parse PDF and DOCX files page-by-page, split extracted text recursively using hierarchical delimiters into overlapping character chunks (600 characters with 100-character overlap) tagged with composite identifiers encoding document ID, physical page number, and chunk index, and store L2-normalized 384-dimensional embedding vectors as binary BLOBs in an embedded relational SQLite database (`vector_chunks`) with foreign-key cascade purge on document deletion or replacement.
* A **Dual-Mode Deterministic Embedding Engine** configured to invoke a cloud embedding model (`text-embedding-004`) when credentials are available, and otherwise compute a deterministic 384-dimensional L2-normalized dense vector combining positional-weighted dual cryptographic word hashes (`MD5`, `SHA-256`), 3-character subword n-gram hashes (`SHA-1`), and 4-character cross-boundary phrase n-gram hashes (`SHA-1`).
* A **Conversational Intent Bypass & Cross-Lingual Expansion Module** that intercepts greetings/capability inquiries prior to vector lookup and expands Devanagari academic terms using a structured domain lexicon (`HINDI_ACADEMIC_MAP`) for factual queries.
* A **Hybrid Retrieval & Dual-Stage Evidence-Gating Engine** that computes cosine similarity augmented by a bounded exact-token lexical boost (`min(0.20, 0.05 × matches)`), filters candidates by minimum threshold (`τ_min = 0.38`), verifies presence of at least one distinctive non-generic content token in the combined retrieved chunks, classifies evidence into `strong` (`≥ 0.52`), `partial` (`[0.38, 0.52)`), or `insufficient`, and suppresses generation with an honest refusal whenever evidence is `insufficient`.
* A **Cross-Document Contradiction Detector & Page-Level Citation Assembler** that groups retrieved chunks by `document_id`, compares extracted two-digit percentage sets across distinct documents to flag policy conflicts, and outputs deduplicated citations mapped uniquely by `(document_id, page_number)`.
* A **Circular Notice Intelligence & Study Synthesis Subsystem** employing prioritized indicator-based regular expressions (`"on or before"`, `"deadline"`, `"last date"`, `"due date"`) to extract true deadlines into an academic calendar table, plus syllabus-grounded practice MCQ and flashcard generators.

---

## 5. BRIEF DESCRIPTION OF THE DRAWINGS

The invention is described with reference to the accompanying schematic and interface figures:

* **Fig. 1** illustrates a schematic block diagram of the complete system architecture (**100**), detailing the Presentation Layer (**110**), Application & RAG Orchestration Layer (**120**), Dual-Stage Retrieval & Guardrail Engine (**130**), Dual-Mode Embedding Engine (**140**), Embedded Relational Vector Store (**150**), and Circular Intelligence Subsystem (**160**).
* **Fig. 2** illustrates the live Conversational AI Chat Interface embodiment demonstrating grounded answer synthesis, `Strong Evidence` badge rendering, and deduplicated clickable page-level citation chips (`MCA_Handbook` p.10, p.6, p.14).
* **Fig. 3** illustrates the personalized Student Dashboard displaying chronologically aggregated academic deadlines extracted from official circulars alongside quick-reference policy cards.
* **Fig. 4** illustrates the Smart Notice & Circular Board showing automated AI summaries, prioritized deadline badges, and departmental/semester metadata tags.
* **Fig. 5** illustrates the AI Study Assistant interface generating syllabus-grounded 4-option multiple-choice practice questions with an explicit revision disclaimer.
* **Fig. 6** illustrates the role-protected Administrator Dashboard showing indexed document counts, vector chunk totals (`383` chunks), chunk inspection controls, and the Unanswered / Low-Evidence Queries log.

```text
   [110 Client UI: React 18 SPA — Chat | Dashboard | Notices | Study | Admin]
                                      |
                                      v
  +------------------------------------------------------------------------+
  | [120 FastAPI RAG Orchestrator]                                         |
  |   [122 Intent Bypass Gate] --(Greeting/Help)--> [124 Personalized Intro]|
  |            | (Factual Query)                                           |
  |            v                                                           |
  |   [126 Cross-Lingual Expander (HINDI_ACADEMIC_MAP)]                    |
  |            |                                                           |
  |            v                                                           |
  |   [140 Dual-Mode 384-d Embedding Engine]                               |
  |       (Cloud text-embedding-004  OR  Deterministic MD5/SHA1/SHA256)    |
  |            |                                                           |
  |            v                                                           |
  |   [130 Hybrid Retrieval & Dual-Stage Evidence Gate]                    |
  |       - Cosine Sim + Bounded Lexical Boost <= 0.20                     |
  |       - Threshold Filter (min = 0.38, strong = 0.52)                   |
  |       - Distinctive Content-Token Verifier (Generic Stop-word Strip)   |
  |       - [134 Contradiction Detector: Cross-Doc Percentage Diff]        |
  |            |                                     |                     |
  |     (insufficient)                        (strong/partial)             |
  |            v                                     v                     |
  |   [136 Abstention Refusal]           [138 Grounded Synthesis +         |
  |    & Gap Log Entry                    Page-Deduplicated Citations]     |
  +------------------------------------------------------------------------+
             ^                                     ^
             |                                     |
  +---------------------------------+  +-----------------------------------+
  | [150 Embedded SQLite DB]        |  | [160 Ingestion & Notice Pipeline] |
  | - vector_chunks (float32 BLOB)  |  | - PyMuPDF / python-docx Extractor |
  | - document_chunks, documents    |  | - 600/100 Recursive Chunker       |
  | - notices, academic_events      |  | - Atomic Purge-on-Reindex         |
  | - conversations, messages       |  | - Prioritized Deadline Regex      |
  +---------------------------------+  +-----------------------------------+
```
*Fig. 1. Architectural block diagram of System (100) showing numbered functional components (110)–(160).*

---

## 6. DETAILED DESCRIPTION OF THE PREFERRED EMBODIMENTS

Reference is made in detail to preferred embodiments of the invention illustrated in Figs. 1–6.

### 6.1 Page-Preserving Ingestion & Atomic Chunk Replacement (**160**, **150**)
An administrator uploads a document in `.pdf` or `.docx` format (≤ 25 MB) via a role-protected endpoint. A tracking record is created with status `pending`. PDF files are parsed via PyMuPDF (`fitz`) preserving physical 1-indexed `page_number` attributes; DOCX files are parsed via `python-docx` into sequential page blocks (~1,500 characters). Extracted pages are partitioned recursively using ordered delimiters `["\n\n", "\n", ". ", "; ", " "]` into chunks of at most 600 characters with a 100-character sliding overlap. Each chunk receives a deterministic primary key:

`chunk_id = doc_id + "_p" + page_number + "_c" + chunk_index`

Before storing updated vectors, `vector_store.delete_by_document_id(doc_id)` executes atomic removal of all prior chunk vectors tied to `doc_id`, preventing stale regulatory duplicates.

### 6.2 Dual-Mode 384-Dimensional Embedding Engine (**140**)
The embedding engine generates an L2-normalized vector `v ∈ ℝ³⁸⁴`:
* In **Online Mode**, when an authorized cloud embedding API key is present, it queries `text-embedding-004` and normalizes the returned vector.
* In **Deterministic Offline Mode**, triggered automatically when no key is configured or a cloud call fails, the engine constructs a 384-element float32 accumulator vector as follows:
  1. Lowercase Unicode tokenization extracting alphanumeric tokens `t_i`.
  2. For each token at index `i`, compute positional prior `w(i) = 1.0 + ln(1.0 + 1.0 / (i + 1))`. Project `t_i` via `MD5` modulo 384 adding `1.8 × w(i)` and via `SHA-256` modulo 384 adding `1.2 × w(i)`.
  3. For each token with length ≥ 3, extract sliding 3-character subword n-grams and project via `SHA-1` modulo 384 adding `0.4`.
  4. Across the lowercased full text, extract sliding 4-character cross-boundary n-grams and project via `SHA-1` modulo 384 adding `0.15`.
  5. Normalize `v` by its Euclidean norm when `||v||₂ > 10⁻⁶`.

Each vector is serialized directly via raw IEEE-754 float32 byte array (`tobytes()`) into the `embedding_blob` column of SQLite table `vector_chunks` (**150**).

### 6.3 Conversational Intent Bypass Router (**122**, **124**)
Every incoming user query passes first through `is_conversational_or_greeting(query)` (**122**). Punctuation is stripped and lowercase tokens are compared against greetings (`"hi"`, `"hello"`, `"hey"`, `"hola"`, `"namaste"`, `"good morning"`, `"good evening"`, `"good afternoon"`) and regular-expression capability patterns spanning both English (`"what can you do"`, `"who are you"`, `"what are your features"`, `"help"`) and transliterated Hindi (`"aap kya kar sakte ho"`, `"aap kaun ho"`). When matched, the pipeline skips retrieval and returns a personalized capability overview (**124**) incorporating the authenticated user's profile name, logged with `citations = []`.

### 6.4 Cross-Lingual Academic Query Expander (**126**)
Non-greeting queries pass through `_expand_query()`, which scans for domain-specific Devanagari keywords in `HINDI_ACADEMIC_MAP` (including `उपस्थिति → attendance`, `परीक्षा → examination exam`, `शुल्क → fees fee`, `छात्रावास → hostel`, `पुनर्मूल्यांकन → revaluation`, `अंतिम तिथि → deadline date`, `छात्रवृत्ति → scholarship`, `पाठ्यक्रम → syllabus course`, `हॉल टिकट → hall ticket admit card`) and appends corresponding English tokens to the query string prior to embedding and lexical matching.

### 6.5 Hybrid Retrieval, Dual-Stage Evidence Gate & Contradiction Detector (**130**, **134**)
The embedded query vector `q` is compared against stored chunk vectors `cᵢ` (optionally filtered by `category`) via dot-product cosine similarity over L2-normalized vectors. A bounded lexical overlap boost rewards exact keyword presence for terms longer than 3 characters:

`final_score = (q · cᵢ) + min(0.20, 0.05 × matched_terms)`

Only chunks with `final_score ≥ 0.38` are retained and sorted descending up to `top_k = 4`.

In the **second gating stage**, distinctive topical query tokens are isolated by removing domain-generic terms (`"what"`, `"is"`, `"the"`, `"university"`, `"policy"`, `"student"`, `"students"`, `"rules"`, `"tell"`, `"me"`, `"about"`, etc.) and requiring length > 3. If the count of distinctive tokens appearing verbatim inside the concatenated retrieved chunk text equals zero, the pipeline forcefully returns `([], "insufficient", False)`. Otherwise:
* `top_score ≥ 0.52` → `evidence_level = "strong"`
* `0.38 ≤ top_score < 0.52` → `evidence_level = "partial"`

For multi-document result sets (`≥ 2` distinct `document_id`s), `_detect_conflicts()` (**134**) extracts sets of two-digit percentage expressions (`(\d{2})%`) grouped by document ID and raises `has_conflict = True` whenever two distinct source documents express unequal percentage sets.

### 6.6 Grounded Answer Synthesis, Abstention & Citation Assembly (**136**, **138**)
If `evidence_level == "insufficient"`, an explicit abstention refusal (**136**) is emitted and persisted in `messages`, automatically surfacing inside the Administrator Dashboard's **Unanswered / Low-Evidence Queries** gap log (Fig. 6). Otherwise, the answer synthesizer (**138**) invokes `gemini-2.5-flash` (when keyed) or a deterministic sentence-extractive grounded synthesizer (when offline), constraining statements strictly to retrieved chunks and appending conflict notices if `has_conflict == True`. Citations are deduplicated by unique `(document_id, page_number)` tuple and returned with exact document titles, page numbers, excerpts (≤ 220 characters), and hybrid scores (Fig. 2).

### 6.7 Prioritized Circular Deadline Extraction & Study Synthesis (**160**)
When circulars are ingested, `NoticeService` classifies categories (`examination`, `fees`, `scholarship`, `admission`, `placement`, `events`, `general`) and evaluates an ordered cascade of regular expressions prioritizing dates preceded by deadline indicators (`"on or before"`, `"before"`, `"by"`, `"deadline:"`, `"last date:"`, `"due date:"`) ahead of unlabelled publication dates. Extracted deadlines populate `academic_events` for display on the Student Dashboard (Fig. 3) and Notice Board (Fig. 4). The Study Assistant (Fig. 5) generates syllabus-grounded 4-option MCQs with explanations and flip flashcards labeled with a non-official-exam revision disclaimer.

![Fig. 2. Grounded Chat Interface with Citations](screenshots/01_ai_chat_grounded_response.png)
*Fig. 2. Live execution embodiment of grounded response synthesis and page-level citation chips (MCA_Handbook p.10, p.6, p.14).*

![Fig. 3. Personalized Student Dashboard](screenshots/02_student_dashboard.png)
*Fig. 3. Personalized Student Dashboard displaying chronologically extracted academic deadlines and circular previews.*

![Fig. 4. Smart Notice & Circular Board](screenshots/03_smart_notices_circulars.png)
*Fig. 4. Smart Notice & Circular Board with prioritized deadline badges and automated departmental/semester parsing.*

![Fig. 5. AI Study Assistant](screenshots/04_ai_study_assistant.png)
*Fig. 5. Syllabus-grounded AI Study Assistant generating practice MCQs with revision disclaimers.*

![Fig. 6. University Administrator Dashboard](screenshots/05_admin_portal_chunk_inspector.png)
*Fig. 6. Administrator Portal displaying 383 indexed vector chunks and the Unanswered / Low-Evidence Queries gap log.*

---

## 7. CLAIMS

**I/We Claim:**

1. **A computer-implemented system (100) for dual-stage evidence-gated institutional knowledge governance**, comprising:
   * a processor and memory storing executable instructions implementing:
     * **(a)** a document ingestion module (**160**) configured to extract text page-by-page from multi-format institutional documents while retaining physical 1-indexed page numbers, recursively partition the extracted text into overlapping chunks tagged with composite identifiers encoding document ID, physical page number, and chunk index, and atomically purge previously stored vectors for a given document ID prior to re-indexing;
     * **(b)** a dual-mode 384-dimensional embedding engine (**140**) configured to generate L2-normalized dense embeddings via a cloud embedding model when an API credential is configured, and to deterministically generate L2-normalized 384-dimensional float32 vectors using positional-weighted dual cryptographic word hashes, 3-character subword n-gram hashes, and 4-character cross-boundary phrase n-gram hashes when running offline;
     * **(c)** an embedded relational vector store (**150**) persisting said L2-normalized vectors as binary float32 BLOBs inside relational tables alongside document, page, category, and metadata fields without requiring an external vector database server;
     * **(d)** a conversational intent bypass router (**122**) configured to intercept greeting and assistant-capability inquiries prior to vector search and return a personalized capability overview;
     * **(e)** a cross-lingual query expander (**126**) configured to augment Devanagari academic keywords with corresponding English regulatory terms prior to query embedding;
     * **(f)** a hybrid retrieval and dual-stage evidence-gating engine (**130**) configured to rank stored chunks by cosine similarity combined with a bounded exact-token lexical boost, apply a minimum score threshold filter, verify presence of at least one distinctive non-generic query content token within the combined retrieved chunk text, and output an `insufficient` evidence classification triggering an abstention refusal (**136**) when either gate fails; and
     * **(g)** a grounded synthesis and citation assembly module (**138**) configured to synthesize policy answers constrained exclusively to surviving retrieved chunks, generate deduplicated citations keyed uniquely by `(document_id, page_number)`, and log refused queries into an administrative knowledge-gap log.

2. The system of claim 1, wherein the deterministic offline embedding engine (**140**) applies a positional weight factor `w(i) = 1.0 + ln(1.0 + 1.0 / (i + 1))` to each token at position `i`, projects tokens into hash buckets using both `MD5` (weight `1.8`) and `SHA-256` (weight `1.2`) modulo 384, projects sliding 3-character subword n-grams using `SHA-1` (weight `0.4`) modulo 384, projects sliding 4-character cross-boundary n-grams using `SHA-1` (weight `0.15`) modulo 384, and normalizes the resulting vector to unit Euclidean norm.

3. The system of claim 1, wherein the bounded lexical boost equals `min(0.20, 0.05 × M)`, where `M` is the count of distinct lowercased query tokens having length greater than 3 characters appearing verbatim in a candidate chunk.

4. The system of claim 1, wherein the hybrid retrieval minimum score threshold is configured at `0.38` for `partial` evidence and `0.52` for `strong` evidence, and wherein zero matching distinctive content tokens overrides a passing similarity score to force an `insufficient` evidence refusal.

5. The system of claim 1, further comprising a cross-document numerical contradiction detector (**134**) configured to group retrieved chunks by `document_id`, extract two-digit percentage expressions from each distinct document, assert a conflict flag whenever two or more distinct source documents yield unequal percentage sets, and instruct the synthesis module to alert users to the discrepancy while citing each conflicting document.

6. The system of claim 1, wherein the document ingestion module (**160**) further includes a prioritized circular deadline extractor executing an ordered sequence of regular expressions that prioritizes dates preceded by deadline-indicator terms (`"on or before"`, `"before"`, `"by"`, `"deadline"`, `"last date"`, `"due date"`) over unlabelled publication dates, and persists extracted deadlines into an `academic_events` calendar table.

7. The system of claim 1, wherein the conversational intent bypass router (**122**) matches both English capability patterns and transliterated Hindi (Hinglish) capability patterns against punctuation-stripped lowercase input tokens.

8. The system of claim 1, further comprising an administrative dashboard providing role-protected document upload, indexing status monitoring (`pending`, `processing`, `completed`, `failed`), page-by-page chunk inspection, and inspection of logged `insufficient`-evidence unanswered queries.

9. The system of claim 1, further comprising an AI study assistant module configured to extract syllabus chunks matching a requested topic, synthesize 4-option multiple-choice practice questions with grounded explanations and flip flashcards, and attach an explicit non-official-examination revision disclaimer.

10. **A computer-implemented method for verifiable, evidence-gated institutional question answering**, comprising the steps of:
    * receiving a natural-language user query in a web client (**110**);
    * determining via a conversational intent bypass router (**122**) whether the query is a greeting or capability inquiry, and if so, returning a personalized capability description without querying stored vectors;
    * otherwise expanding Devanagari academic terms in the query with English equivalents (**126**);
    * generating an L2-normalized 384-dimensional query vector via a dual-mode embedding engine (**140**) using either a cloud embedding API or deterministic multi-hash word and n-gram projection;
    * scoring float32 BLOB chunk vectors persisted in an embedded relational database (**150**) using cosine similarity summed with a bounded lexical match boost (`≤ 0.20`);
    * applying a first evidence gate requiring `final_score ≥ 0.38` and a second evidence gate verifying verbatim presence of at least one distinctive non-generic query content token within retrieved chunks;
    * detecting cross-document numerical percentage contradictions (**134**) when retrieved chunks originate from two or more distinct documents;
    * issuing an honest abstention refusal (**136**) and recording the query to an unanswered-query gap log if either evidence gate fails; and
    * synthesizing a strictly grounded answer (**138**) with deduplicated `(document_id, page_number)` source citations if both evidence gates pass.

11. The method of claim 10, wherein each document uploaded for indexing undergoes recursive delimiter-hierarchy splitting (`["\n\n", "\n", ". ", "; ", " "]`) targeting 600-character chunks with 100-character overlap while retaining physical 1-indexed page numbers, and atomically purges prior chunks associated with the same document ID prior to inserting newly generated vectors.

12. **A non-transitory computer-readable storage medium** storing executable instructions that, when executed by one or more processors, cause the processors to perform the method of claim 10.

---

## 8. ABSTRACT

A computer-implemented system and method (**100**) for verifiable, bilingual, and offline-resilient institutional knowledge governance is disclosed. Official university PDF and DOCX documents are parsed page-by-page, segmented recursively into overlapping 600-character chunks retaining physical page numbers, and embedded into L2-normalized 384-dimensional float32 vectors via a dual-mode engine supporting cloud neural embeddings or deterministic multi-hash word and subword n-gram fallback stored directly as binary BLOBs inside SQLite (**150**). Incoming queries pass through a conversational intent bypass router (**122**) before undergoing cross-lingual Hindi–English keyword expansion (**126**), hybrid cosine–lexical scoring (`boost ≤ 0.20`), and a dual-stage evidence-sufficiency gate (**130**) combining score thresholding (`0.38`/`0.52`) with distinctive content-token verification. Ungrounded queries trigger honest abstention refusals logged for administrative gap analysis (**136**), while supported queries trigger cross-document numerical contradiction checks (**134**) and grounded synthesis with deduplicated page-level citations (**138**). Prioritized regex parsing extracts actionable circular deadlines automatically. *(Principal Drawing: **Fig. 1**)*
