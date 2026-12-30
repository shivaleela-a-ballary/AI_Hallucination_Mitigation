# Chapter 5: Requirements (Pages 35 to 40) - Calibrated with Concise Text

def get_chapter5():
    pages = []

    # Page 35
    p35 = r"""\chapter{Requirements}

\section{Software Requirements Specification}
The software requirements for the AI Hallucination Mitigation System specify the runtime operating systems, development programming languages, computational libraries, deep learning frameworks, and database drivers necessary to construct and deploy the platform using modern open-source standards.

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Layer} & \textbf{Tool / Library} & \textbf{Operational Role} \\
\hline
Operating System & Windows 11 / Ubuntu Linux & 64-bit host OS for runtime execution \\
Backend Runtime & Python 3.10+ / FastAPI & Asynchronous REST API server (port 8000) \\
Neural Framework & PyTorch 2.1+ / Transformers & DeBERTa-v3 cross-encoder and token logits \\
Embeddings & Sentence-Transformers & \texttt{all-MiniLM-L6-v2} dense encoding \\
Vector Database & FAISS (CPU / AVX2) & Sub-millisecond dense cosine search \\
Database Engine & MongoDB Atlas / In-Memory & Dual-mode document persistence \\
Frontend Stack & React 19 / TypeScript / Vite & Interactive Single-Page Application (port 8080) \\
\hline
\end{tabularx}
\caption{Software Platform and Programming Environment Specifications}
\label{tab:software_specs}
\end{table}

\begin{figure}[H]
\centering
\imageplaceholder{2.4cm}{Figure 5.1: Three-Tier Software Deployment Architecture}
\caption{Three-Tier Software Deployment Architecture}
\label{fig:deployment_arch}
\end{figure}

\newpage
"""
    pages.append(p35)

    # Page 36
    p36 = r"""\section{Hardware Requirements Specification}
A paramount design objective of this research is computational democratizability: the entire multi-stage verification framework must run efficiently on consumer-grade workstation hardware without demanding enterprise cloud GPU clusters or expensive high-bandwidth memory (HBM).

All models utilized in the pipeline have been deliberately optimized for CPU execution. The embedding model (\texttt{all-MiniLM-L6-v2}) occupies 80MB of RAM, and the cross-encoder NLI model (\texttt{nli-deberta-v3-small}) occupies 280MB, ensuring that active inference operates comfortably within 1.5GB of RAM.

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|l|}
\hline
\textbf{Hardware Component} & \textbf{Minimum Specification} & \textbf{Recommended Specification} \\
\hline
Processor (CPU) & Intel Core i5 / AMD Ryzen 5 & Intel Core i7 / AMD Ryzen 7 (8 Cores) \\
System Memory (RAM) & 8 GB DDR4 & 16 GB DDR4 / DDR5 \\
Primary Storage & 20 GB free space (SSD) & 50 GB NVMe M.2 Solid State Drive \\
Graphics Processing & Integrated Graphics (CPU Only) & NVIDIA RTX 3060 (6GB VRAM, CUDA 11.8+) \\
Network Interface & Standard Broadband & 100 Mbps Low-Latency Connection \\
\hline
\end{tabularx}
\caption{Minimum and Recommended Hardware Resource Requirements}
\label{tab:hardware_specs}
\end{table}

\begin{figure}[H]
\centering
\imageplaceholder{2.4cm}{Figure 5.2: Hardware Resource Allocation and Model VRAM / RAM Footprint}
\caption{Hardware Resource Allocation and Model VRAM / RAM Footprint}
\label{fig:hardware_allocation}
\end{figure}

\newpage
"""
    pages.append(p36)

    # Page 37
    p37 = r"""\section{Functional Requirements}
The functional requirements describe the concrete actions, transformations, data processing pipelines, and user services that the system must execute:

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Req ID} & \textbf{Requirement Name} & \textbf{Operational Description} \\
\hline
\texttt{FR-01} & Claim Stance Verification & Classify veracity as \texttt{SUPPORTED}, \texttt{REFUTED}, or \texttt{UNCERTAIN}. \\
\texttt{FR-02} & Answer Fact-Checking & Decompose LLM responses into claims and compute risk heatmaps. \\
\texttt{FR-03} & Grounded RAG Q\&A & Retrieve multi-source evidence and synthesize answers with citations. \\
\texttt{FR-04} & Document Ingestion & Upload PDF/TXT/MD files with 500-token chunking and indexing. \\
\texttt{FR-05} & Multi-Source Retrieval & Query BM25, FAISS, Wikipedia, Semantic Scholar, and arXiv via RRF. \\
\hline
\end{tabularx}
\caption{Functional Requirements Specification (FR-1 through FR-5)}
\label{tab:fr_specs_part1}
\end{table}

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Req ID} & \textbf{Requirement Name} & \textbf{Operational Description} \\
\hline
\texttt{FR-06} & Knowledge Graph Generation & Extract SVO triplets and render interactive color-coded graph canvas. \\
\texttt{FR-07} & Token Uncertainty Tracking & Compute next-token predictive entropy and perplexity over generated text. \\
\texttt{FR-08} & Symbolic Contradiction Rules & Enforce regex-based numerical, temporal, and polarity filters. \\
\texttt{FR-09} & Forensic Pattern Diagnosis & Diagnose flagged errors against catalog of 12 distortion patterns. \\
\texttt{FR-10} & Dual-Mode Audit Persistence & Persist audit logs to MongoDB Atlas with in-memory caching fallback. \\
\hline
\end{tabularx}
\caption{Functional Requirements Specification (FR-6 through FR-10)}
\label{tab:fr_specs_part2}
\end{table}

\newpage
"""
    pages.append(p37)

    # Page 38
    p38 = r"""\section{Non-Functional Requirements}
Non-functional requirements specify the operational quality attributes, performance constraints, reliability boundaries, and security standards enforced across the system:

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{NFR ID} & \textbf{Quality Attribute} & \textbf{Target Specification and Operational Boundary} \\
\hline
\texttt{NFR-01} & Verification Latency & Single-claim verification latency must not exceed $1.0$s on CPU. \\
\texttt{NFR-02} & High Availability & 99.9\% uptime with zero-config thread-safe in-memory database fallback. \\
\texttt{NFR-03} & System Scalability & FAISS vector search must maintain sub-25ms response over 50,000 chunks. \\
\texttt{NFR-04} & UI Responsiveness & Interactive elements and graph canvas render within 100ms. \\
\texttt{NFR-05} & Data Security & Zero external transmission of private user documents; isolated API keys. \\
\texttt{NFR-06} & Portability & Execute identically across Windows, Linux, and macOS without changes. \\
\hline
\end{tabularx}
\caption{Non-Functional Requirements Specification (NFR-1 through NFR-6)}
\label{tab:nfr_specs}
\end{table}

\begin{figure}[H]
\centering
\imageplaceholder{2.4cm}{Figure 5.3: Use Case Diagram for User and Researcher Interacting with Mitigation Pipeline}
\caption{Use Case Diagram for User and Researcher Interacting with Mitigation Pipeline}
\label{fig:use_case}
\end{figure}

\newpage
"""
    pages.append(p38)

    # Page 39
    p39 = r"""\section{Interface Requirements}
The interface requirements specify the communication protocols, data interchange formats, and API contracts connecting client applications with the core verification engine:

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|l|X|}
\hline
\textbf{Endpoint Path} & \textbf{HTTP} & \textbf{Input Payload} & \textbf{Returned Response Structure} \\
\hline
\texttt{/api/verify} & POST & \texttt{\{claim, evidence\}} & Stance label, confidence score, method breakdown \\
\texttt{/api/verify/answer} & POST & \texttt{\{answer, context\}} & List of decomposed claims, risk score \\
\texttt{/api/rag/ask} & POST & \texttt{\{query, top\_k\}} & Evidence-grounded answer text, cited source list \\
\texttt{/api/corpus/upload} & POST & Multi-part file form & Document ID, filename, chunk count, index status \\
\texttt{/api/corpus/documents} & GET & None & Array of indexed document metadata records \\
\texttt{/api/history} & GET & \texttt{?limit=50} & Chronological verification audit log items \\
\texttt{/api/health} & GET & None & System status, model loading state, active DB mode \\
\hline
\end{tabularx}
\caption{RESTful API Endpoint Definitions and Payload Specifications}
\label{tab:api_endpoints}
\end{table}

All endpoints communicate via standard JSON payloads over HTTPS, adhering to OpenAPI 3.0 standards with automated interactive Swagger documentation hosted at \texttt{/docs}.

\newpage
"""
    pages.append(p39)

    # Page 40
    p40 = r"""\section{Data Requirements and Database Schema Specifications}
The data persistence layer is engineered to capture comprehensive audit logs of all queries, extracted claims, retrieved evidence documents, and verification decisions. The database schema is defined as a flexible document-oriented structure compatible with both MongoDB Atlas and the local thread-safe in-memory cache:

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|l|X|}
\hline
\textbf{Collection} & \textbf{Field Name} & \textbf{Data Type} & \textbf{Description} \\
\hline
\texttt{verifications} & \texttt{\_id} & ObjectId / UUID & Unique identifier for the verification session \\
 & \texttt{claim} & String & Evaluated atomic proposition string \\
 & \texttt{stance} & String & Decision: \texttt{SUPPORTED}, \texttt{REFUTED}, \texttt{UNCERTAIN} \\
 & \texttt{confidence} & Float & Calibrated consensus score $\in [0.0, 1.0]$ \\
 & \texttt{nli\_probs} & Object & Entailment, contradiction, neutral probabilities \\
 & \texttt{evidence} & Array & Retrieved premise text chunks with source IDs \\
 & \texttt{patterns} & Array & Flagged forensic distortion pattern identifiers \\
 & \texttt{timestamp} & DateTime & ISO-8601 audit creation timestamp \\
\hline
\texttt{documents} & \texttt{\_id} & ObjectId / UUID & Unique document identifier \\
 & \texttt{filename} & String & Source document name \\
 & \texttt{chunks} & Array & Text chunks with character offset spans \\
 & \texttt{vector\_ids} & Array & Integer indices mapped into FAISS index \\
\hline
\end{tabularx}
\caption{Database Schema Entities, Attributes, and Data Types}
\label{tab:database_schema}
\end{table}

This structured data schema guarantees complete enterprise auditability, enabling retrospective analysis and continuous system optimization.

\newpage
"""
    pages.append(p40)

    return "".join(pages)
