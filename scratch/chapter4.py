# Chapter 4: Methodology (Pages 23 to 34) - Perfectly Tuned

def get_chapter4():
    pages = []

    # Page 23
    p23 = r"""\chapter{Methodology (How the Project is Carried Out)}

\section{End-to-End System Architecture Overview}
The methodology of the proposed AI Hallucination Mitigation System is structured as a decoupled, multi-tier asynchronous architecture designed to deliver verifiable, evidence-grounded generative AI. The system integrates five primary functional tiers:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Presentation Layer:} A Single-Page Application (SPA) built with React 19, TypeScript, and Tailwind CSS, featuring an interactive verification portal, dynamic claim risk heatmaps, corpus document explorers, and an interactive Knowledge Graph visualization canvas.
    \item \textbf{API Routing and Orchestration Layer:} An asynchronous FastAPI application gateway managing request lifecycles, user authentication, and execution dispatching.
    \item \textbf{Multi-Source Hybrid Retrieval Engine:} An information retrieval subsystem combining sparse BM25 lexical search with dense FAISS inner-product vector search across open academic APIs and local scientific corpora using Reciprocal Rank Fusion.
    \item \textbf{AI/ML Verification Engine:} A modular analytical pipeline executing atomic claim decomposition, cross-encoder Natural Language Inference (DeBERTa-v3), token predictive uncertainty estimation (GPT-2), and symbolic rule-based contradiction filtering.
    \item \textbf{Dual-Mode Persistence Layer:} An enterprise database management system utilizing MongoDB Atlas with automatic fallback to an in-memory dictionary cache.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 4.1: High-Level End-to-End System Workflow Diagram}
\caption{High-Level End-to-End System Workflow Diagram}
\label{fig:methodology_workflow}
\end{figure}

\newpage
"""
    pages.append(p23)

    # Page 24
    p24 = r"""\section{Data Collection and Benchmark Preparation}
To guarantee empirical authenticity and reproducibility without synthetic simulation, the system's evaluation and grounding pipelines are anchored in the \textbf{SciFact Scientific Corpus}. Created by the Allen Institute for AI, SciFact is a peer-reviewed benchmark comprising 5,183 scientific papers and 1,409 expert-annotated scientific claims spanning biomedicine, genomics, epidemiology, and biochemistry.

The corpus preparation and indexing pipeline proceeds as follows:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Corpus Ingestion:} The 5,183 research papers (provided in JSONL format with paper ID, title, and abstract sentences) are ingested and structured into document entities.
    \item \textbf{Sentence-Level Chunking:} Document abstracts are segmented into discrete sentence units using regular expression boundary matching and spaCy dependency analysis, preserving sentence-index mappings essential for evidence attribution.
    \item \textbf{Text Normalization:} Text segments undergo standardized Unicode normalization and whitespace consolidation while strictly preserving specialized biomedical nomenclature.
    \item \textbf{Benchmark Preparation:} The 300 claims from the SciFact development set (\texttt{claims\_dev.jsonl}) are structured with ground-truth cited document annotations.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 4.2: Decoupled Multi-Tier System Architecture Diagram}
\caption{Decoupled Multi-Tier System Architecture Diagram}
\label{fig:tier_architecture}
\end{figure}

\newpage
"""
    pages.append(p24)

    # Page 25
    p25 = r"""\section{Multi-Source Hybrid Retrieval Engine}
A fundamental limitation of traditional RAG systems is their reliance on a single retrieval modality. Pure lexical systems (BM25) excel at locating rare keywords and entity names but fail on semantic paraphrases. Conversely, pure dense vector retrievers excel at conceptual similarity but struggle with exact technical identifier lookups.

To achieve optimal retrieval performance, our methodology implements a parallel multi-source hybrid retrieval engine:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Sparse Lexical Indexing (BM25Okapi):} The entire corpus of 5,183 scientific papers is indexed using BM25Okapi over alphanumeric tokens with parameters $k_1 = 1.5$ and $b = 0.75$.
    \item \textbf{Dense Semantic Indexing (FAISS):} Each document passage is converted into a 384-dimensional dense vector using \texttt{sentence-transformers/all-MiniLM-L6-v2}. Embeddings are $L_2$-normalized and indexed in a FAISS \texttt{IndexFlatIP} structure for exact cosine similarity calculation.
    \item \textbf{External API Connectors:} In addition to local documents, the engine interfaces dynamically with the Wikipedia REST API, Semantic Scholar API, and arXiv API.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 4.3: Multi-Source Hybrid Retrieval and Reciprocal Rank Fusion Pipeline}
\caption{Multi-Source Hybrid Retrieval and Reciprocal Rank Fusion Pipeline}
\label{fig:hybrid_retrieval_pipeline}
\end{figure}

\newpage
"""
    pages.append(p25)

    # Page 26
    p26 = r"""\section{Reciprocal Rank Fusion (RRF) and Score Normalization}
When merging candidate document lists from heterogeneous retrieval modalities, direct linear score combination often produces calibration bias. To overcome this challenge, our methodology incorporates \textbf{Reciprocal Rank Fusion (RRF)}:
\begin{equation}
\text{RRF}(d) = \sum_{m \in M} \frac{1}{k_0 + r_m(d)}
\end{equation}
where $r_m(d)$ denotes the 1-based rank position of document $d$ in modality $m$, and $k_0 = 60$ is a smoothing constant.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Corpus / Benchmark} & \textbf{Total Scale} & \textbf{Document Structure} \\
\hline
SciFact Research Corpus & 5,183 scientific papers & Title, Abstract sentences, Structured metadata \\
SciFact Dev Claims & 300 expert claims & Claim string, Cited document IDs, Ground truth stance \\
Wikipedia API & Dynamic open web & Top-$k$ encyclopedic summary extracts \\
Semantic Scholar API & 200M+ academic papers & Title, Abstract, Citation velocity, Open access PDF \\
\hline
\end{tabularx}
\caption{Benchmark Dataset Specifications (SciFact and Reference Corpora)}
\label{tab:benchmark_specs}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|l|l|}
\hline
\textbf{Embedding Model} & \textbf{Dimensions} & \textbf{Max Tokens} & \textbf{Intended Domain} \\
\hline
\texttt{all-MiniLM-L6-v2} & 384 & 256 & General English / High throughput \\
\texttt{SciBERT-scivocab-uncased} & 768 & 512 & Scientific and biomedical literature \\
\texttt{bge-small-en-v1.5} & 384 & 512 & High-precision dense retrieval \\
\hline
\end{tabularx}
\caption{Embedding Models Evaluated for Dense Vector Retrieval}
\label{tab:embedding_models}
\end{table}

\newpage
"""
    pages.append(p26)

    # Page 27
    p27 = r"""\section{Context Construction and Grounded LLM Prompt Orchestration}
Once the top-$k$ evidence passages have been retrieved and reranked via Reciprocal Rank Fusion, the orchestration layer constructs an evidence-grounded prompt. The design of the context prompt is critical: if unconstrained, generative language models tend to ignore retrieved passages in favor of internal parametric biases.

To prevent attention drift, our methodology employs a structured prompt engineering protocol managed via LangChain:
\begin{enumerate}[leftmargin=18pt,itemsep=3pt]
    \item \textbf{System Instruction Header:} Establishes strict behavioral guardrails instructing the LLM to act exclusively as an evidence-grounded synthesizer. The model is commanded to state "Insufficient evidence to answer" whenever retrieved context does not substantiate the query.
    \item \textbf{Structured Evidence Blocks:} Each retrieved document chunk is injected with explicit metadata tags, including source name, document title, and unique passage identifiers (e.g., \texttt{[Source: SciFact Doc \#142]}).
    \item \textbf{Inline Citation Enforcement:} The generative model is instructed to append bracketed citation tokens directly following every asserted sentence, linking claims to specific evidence blocks.
\end{enumerate}

This structured prompt construction provides the generative model with clear contextual boundaries, drastically minimizing extrinsic hallucinations during response synthesis.

\newpage
"""
    pages.append(p27)

    # Page 28
    p28 = r"""\section{Atomic Claim Decomposition and Proposition Extraction}
Evaluating the factual validity of an entire generated response monolithically is fundamentally flawed: a multi-sentence paragraph may contain four factual truths and one subtle fabrication. If evaluated as a whole, NLI cross-encoders often produce indeterminate neutral classifications or overlook localized errors.

To achieve fine-grained auditability, our methodology executes \textbf{Atomic Claim Decomposition}:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Syntactic Parsing:} The generated response is parsed using spaCy's dependency parser and Part-of-Speech tagger to identify sentence boundaries, clausal coordinators ("and", "but"), and subordinate conjunctions ("because", "although").
    \item \textbf{Clausal Proposition Splitting:} Compound and complex sentences are split along clausal boundaries into independent propositions.
    \item \textbf{Coreference Resolution and Entity Binding:} Pronominal references ("it", "they") within subordinate clauses are resolved and replaced with explicit antecedent entities, yielding fully self-contained atomic claims.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 4.4: Multi-Signal Ensemble Hallucination Detection Framework}
\caption{Multi-Signal Ensemble Hallucination Detection Framework}
\label{fig:multi_signal_ensemble}
\end{figure}

Each extracted atomic claim $c_i$ is treated as an independent hypothesis for downstream cross-encoder verification.

\newpage
"""
    pages.append(p28)

    # Page 29
    p29 = r"""\section{Cross-Encoder Natural Language Inference Pipeline}
The core verification engine relies on Natural Language Inference (NLI) to determine the logical relationship between a retrieved premise passage $P$ and an extracted claim hypothesis $H$.

Our methodology deploys \texttt{cross-encoder/nli-deberta-v3-small}. Premise and hypothesis are concatenated into: $[\text{CLS}] \; P \; [\text{SEP}] \; H \; [\text{SEP}]$. Full cross-attention computes token-to-token representations, yielding probabilities via softmax: $(P_{\text{ent}}, P_{\text{con}}, P_{\text{neu}}) = \text{Softmax}(\mathbf{W} \cdot \mathbf{h}_{\text{CLS}} + \mathbf{b})$.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|l|}
\hline
\textbf{Parameter} & \textbf{BM25 Sparse Config} & \textbf{Dense FAISS Config} \\
\hline
Tokenizer & Alphanumeric regex (lowercase) & WordPiece / Byte-Pair Encoding \\
Dimension & Vocabulary size ($|V| \approx 32,000$) & 384 dimensions (dense float32) \\
Top-$K$ Candidates & 10 candidate documents & 10 candidate documents \\
Fusion Smoothing & $k_0 = 60$ & $k_0 = 60$ \\
\hline
\end{tabularx}
\caption{Sparse vs. Dense vs. Hybrid Retrieval Hyperparameters}
\label{tab:retrieval_hyperparams}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Raw NLI Output} & \textbf{Mapped Stance} & \textbf{Operational Interpretation} \\
\hline
Entailment & \texttt{SUPPORTED} & Premise conclusively substantiates the claim \\
Contradiction & \texttt{REFUTED} & Premise directly contradicts the claim \\
Neutral & \texttt{UNCERTAIN} & Evidence is insufficient to confirm or deny \\
\hline
\end{tabularx}
\caption{Natural Language Inference Model Configuration and Class Label Mapping}
\label{tab:nli_mapping}
\end{table}

\newpage
"""
    pages.append(p29)

    # Page 30
    p30 = r"""\section{Token-Level Uncertainty Estimation and Entropy Heuristics}
In addition to external evidence inference, the internal generation dynamics of the language model provide valuable signals regarding factual integrity. When a model generates text grounded in memorized facts, the output token probabilities are typically peaked and confident. When hallucinating, the model's predictive entropy often rises sharply.

To capture this intrinsic signal without modifying model weights, our methodology integrates an autoregressive token uncertainty estimation module using GPT-2 token probability heuristics. For a sequence of generated tokens $(y_1, y_2, \dots, y_L)$, the predictive entropy at each step $t$ is defined as:
\begin{equation}
H(y_t \mid y_{<t}) = -\sum_{v \in V} P(y_t = v \mid y_{<t}) \log P(y_t = v \mid y_{<t})
\end{equation}
The sequence-level uncertainty is quantified via normalized Negative Log-Likelihood (NLL) and perplexity:
\begin{equation}
\text{NLL}(R) = -\frac{1}{L} \sum_{t=1}^{L} \log P(y_t \mid y_{<t}), \quad \text{Perplexity}(R) = \exp(\text{NLL}(R))
\end{equation}

When evaluating an atomic claim $c_i$, if local token uncertainty exceeds an empirically calibrated threshold $\tau_U = 2.45$, the system triggers an uncertainty penalty, down-weighting affirmative confidence and preventing false certainty on unsupported statements.

\newpage
"""
    pages.append(p30)

    # Page 31
    p31 = r"""\section{Symbolic Contradiction Filtering}
Neural NLI cross-encoders occasionally suffer from blindness to subtle numerical discrepancies, swapped dates, or negated polarity particles.

To eliminate these false entailments, our methodology incorporates a high-precision \textbf{Symbolic Contradiction Filter}: numerical magnitude parsing, chronological event checks, and directional polarity alignment.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Rule Category} & \textbf{Detection Mechanism} & \textbf{Action on Violation} \\
\hline
Numerical Conflict & Regex integer / float extractor & Force \texttt{REFUTED} if values differ by $> 5\%$ \\
Temporal Conflict & Four-digit year / date parser & Force \texttt{REFUTED} on incompatible dates \\
Polarity Inversion & Antonym / negation lexicons & Force \texttt{REFUTED} on directional mismatch \\
Entity Hallucination & Named entity recognition overlap & Force \texttt{UNCERTAIN} if entity absent in evidence \\
\hline
\end{tabularx}
\caption{Symbolic Contradiction Filter Heuristic Rule Categories}
\label{tab:symbolic_rules}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|c|l|}
\hline
\textbf{Signal Component} & \textbf{Weight ($\alpha_i$)} & \textbf{Mathematical Representation} \\
\hline
Cross-Encoder NLI Stance & $0.55$ & Softmax probability $P_{\text{ent}}$ \\
Dense Vector Similarity & $0.20$ & Cosine similarity $S_{\text{cos}}(\mathbf{v}_c, \mathbf{v}_p)$ \\
Predictive Uncertainty & $0.15$ & Exponential normalized logit certainty $(1 - \tilde{U})$ \\
Symbolic Rule Penalty & $0.10$ & Binary rule violation indicator $\delta_{\text{rule}}$ \\
\hline
\end{tabularx}
\caption{Multi-Signal Ensemble Fusion Weight Configuration}
\label{tab:ensemble_weights}
\end{table}

\newpage
"""
    pages.append(p31)

    # Page 32
    p32 = r"""\section{Multi-Signal Stance Scoring Formulation and Calibration}
To produce a robust, well-calibrated final verification decision for each atomic claim $c_i$, our methodology unifies the four analytical signals into a single calibrated consensus score $S_{\text{final}}(c_i)$:
\begin{equation}
S_{\text{final}}(c_i) = \alpha_1 P_{\text{ent}} + \alpha_2 S_{\text{cos}}(c_i, P) + \alpha_3 (1 - \tilde{U}(c_i)) - \alpha_4 \delta_{\text{rule}}
\end{equation}
where $P_{\text{ent}}$ is the DeBERTa-v3 entailment probability, $S_{\text{cos}}$ is dense cosine similarity, $\tilde{U}$ is normalized token predictive uncertainty, and $\delta_{\text{rule}} \in \{0, 1\}$ indicates symbolic rule violations. The weights $\alpha_1 = 0.55, \alpha_2 = 0.20, \alpha_3 = 0.15, \alpha_4 = 0.10$ sum to $1.0$.

The final verification stance is mapped according to calibrated decision boundaries:
\begin{equation}
\text{Stance}(c_i) = \begin{cases}
\texttt{SUPPORTED}, & \text{if } S_{\text{final}}(c_i) \ge \tau_{\text{sup}} \text{ and } \delta_{\text{rule}} = 0 \\
\texttt{REFUTED}, & \text{if } P_{\text{con}} \ge \tau_{\text{con}} \text{ or } \delta_{\text{rule}} = 1 \\
\texttt{UNCERTAIN}, & \text{otherwise}
\end{cases}
\end{equation}
where empirical threshold tuning establishes $\tau_{\text{sup}} = 0.65$ and $\tau_{\text{con}} = 0.35$. Claims in the intermediate zone $[0.35, 0.65)$ are classified as \texttt{UNCERTAIN}, preventing ungrounded binary misclassifications.

\newpage
"""
    pages.append(p32)

    # Page 33
    p33 = r"""\section{The 12 Hallucination Forensic Distortion Patterns}
To transform black-box verification into transparent diagnostic explainability, this project introduces a standardized catalog of \textbf{12 Hallucination Forensic Distortion Patterns}:

\begin{table}[H]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Pattern ID} & \textbf{Pattern Name} & \textbf{Diagnostic Failure Logic} \\
\hline
\texttt{PAT-01} & Numerical Distortion & Quantities, percentages, or metrics deviate from source \\
\texttt{PAT-02} & Temporal Discrepancy & Events assigned to incorrect years, dates, or sequences \\
\texttt{PAT-03} & Polarity Inversion & Modifiers inverted (e.g., "suppresses" $\rightarrow$ "promotes") \\
\texttt{PAT-04} & Entity Fabrication & Non-existent author, institution, or drug name introduced \\
\texttt{PAT-05} & Causal Inversion & Correlation or direction of causality reversed \\
\texttt{PAT-06} & Scope Overgeneralization & Narrow sample finding asserted as universal fact \\
\texttt{PAT-07} & Extrinsic Hallucination & Factually plausible assertion devoid of evidence support \\
\texttt{PAT-08} & Intrinsic Contradiction & Claim directly negates explicitly provided context \\
\texttt{PAT-09} & Sycophantic Drift & Model agrees with false premise planted in user query \\
\texttt{PAT-10} & Citation Attribution Error & Real fact attributed to the wrong research paper \\
\texttt{PAT-11} & Semantic Drift & Claim meaning shifts through ambiguous paraphrasing \\
\texttt{PAT-12} & Fictitious Reference & Fabrication of non-existent titles, DOIs, or URLs \\
\hline
\end{tabularx}
\caption{Taxonomy and Operational Logic of the 12 Hallucination Forensic Distortion Patterns}
\label{tab:forensic_patterns}
\end{table}

This taxonomy enables our system to provide users with root-cause diagnostic feedback explaining precisely how and why a hallucination occurred.

\newpage
"""
    pages.append(p33)

    # Page 34
    p34 = r"""\section{Interactive Knowledge Graph Extraction and Dynamic Visualization}
To provide intuitive human-in-the-loop explainability, our methodology incorporates an automated Knowledge Graph (KG) extraction and rendering pipeline:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Entity-Relation Triplet Extraction:} Each verified claim and its supporting evidence passages are processed through an open information extraction pipeline, parsing Subject-Verb-Object (SVO) triplets: $\mathcal{T} = \{(\text{Subject}_k, \text{Relation}_k, \text{Object}_k)\}_{k=1}^{K}$.
    \item \textbf{Graph Topology Construction:} Entities are assigned as graph nodes $V_{\text{graph}}$ and relational verbs as directed edges $E_{\text{graph}}$.
    \item \textbf{Dynamic Stance Color Coding:} Nodes and edges are visually mapped to their verification stance: green nodes denote \texttt{SUPPORTED} facts, red nodes denote \texttt{REFUTED} contradictions, and amber nodes denote \texttt{UNCERTAIN} assertions.
    \item \textbf{Interactive Canvas Rendering:} The graph is rendered in the frontend interface using \texttt{@xyflow/react}, enabling users to zoom, drag, and inspect source evidence cards.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 4.5: Interactive Dynamic Knowledge Graph Extraction and Entity Mapping}
\caption{Interactive Dynamic Knowledge Graph Extraction and Entity Mapping}
\label{fig:kg_extraction}
\end{figure}

This visual layer bridges the gap between complex algorithmic verification and intuitive human oversight.

\newpage
"""
    pages.append(p34)

    return "".join(pages)
