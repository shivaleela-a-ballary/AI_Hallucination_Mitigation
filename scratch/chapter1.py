# Chapter 1: Introduction (Pages 1 to 8) - Calibrated for exact single-page fit

def get_chapter1():
    pages = []

    # Page 1
    p1 = r"""\pagenumbering{arabic}
\setcounter{page}{1}

\chapter{Introduction}

\section{Overview and Background}
Artificial Intelligence (AI) has undergone a historic paradigm shift, moving rapidly from task-specific discriminative algorithms to expansive generative architectures. Central to this evolution is the emergence and widespread deployment of Large Language Models (LLMs). Trained on massive multilingual text corpora, these neural systems demonstrate remarkable capabilities in natural language understanding, open-domain reasoning, text summarization, code generation, and complex conversational problem-solving.

Despite their impressive syntactic fluency, the real-world adoption of Large Language Models remains severely constrained by an intrinsic failure mode known as AI hallucination. An AI hallucination occurs when an autoregressive language model produces statements that deviate from ground truth, factual reality, or verifiable evidence, asserting unfounded claims with high linguistic confidence. Because standard LLMs operate via statistical sequence modeling—predicting the most probable next token given preceding context—they possess no inherent world model or verification feedback loops. In mission-critical applications where factual precision is paramount, unmitigated hallucinations pose substantial ethical, operational, and financial hazards.

To resolve these pressing vulnerabilities without incurring the prohibitive computational cost of full model retraining, this project presents the \textbf{AI Hallucination Mitigation System}. The proposed framework integrates multi-source hybrid retrieval, Reciprocal Rank Fusion, cross-encoder Natural Language Inference, token-level uncertainty estimation, symbolic contradiction filters, and dynamic knowledge graph generation into an end-to-end, transparent, and auditable verification pipeline.

\newpage
"""
    pages.append(p1)

    # Page 2
    p2 = r"""\section{Large Language Models and Autoregressive Architecture}
Modern Large Language Models are predominantly built upon the multi-layer Transformer decoder architecture, utilizing multi-head self-attention mechanisms to capture complex syntactic dependencies and long-range semantic relationships across textual sequences. Given an input token sequence $X = (x_1, x_2, \dots, x_t)$, an autoregressive language model models the joint probability distribution of the sequence by factorizing it into a product of conditional token probabilities:
\begin{equation}
P(X) = \prod_{i=1}^{t} P(x_i \mid x_1, x_2, \dots, x_{i-1}; \theta)
\end{equation}
where $\theta$ denotes the fixed parametric weights acquired during self-supervised pretraining on static corpora. During inference, text generation proceeds iteratively in an autoregressive loop: the model computes unnormalized logit vectors over a discrete vocabulary $V$, applies softmax to derive token probabilities, and samples the next token.

\begin{figure}[H]
\centering
\imageplaceholder{4.2cm}{Figure 1.1: Architecture of Large Language Model Autoregressive Generation}
\caption{Architecture of Large Language Model Autoregressive Generation}
\label{fig:llm_autoregressive}
\end{figure}

While this autoregressive formulation enables exceptional fluency, it fundamentally decouples language generation from factual verification, frequently synthesizing synthetic facts that sound authentic yet remain fabricated.

\newpage
"""
    pages.append(p2)

    # Page 3
    p3 = r"""\section{The Phenomenon of AI Hallucination}
AI hallucination represents a critical vulnerability in generative deep learning systems. Unlike classical software defects that manifest through deterministic runtime crashes or syntax errors, hallucinations manifest as grammatically flawless, authoritative, and stylistically persuasive statements that are factually false or completely unsubstantiated.

In natural language processing literature, hallucinations are categorized into two fundamental operational classes:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Intrinsic Hallucinations:} Instances where the generated text directly contradicts, distorts, or misinterprets contextual information explicitly provided within the input prompt or retrieved source documents.
    \item \textbf{Extrinsic Hallucinations:} Instances where the generated text introduces assertions, entities, or relationships that cannot be substantiated, grounded, or confirmed by any external evidence.
\end{enumerate}

\begin{figure}[H]
\centering
\imageplaceholder{4.2cm}{Figure 1.2: Intrinsic vs. Extrinsic Hallucination Divergence Mechanics}
\caption{Intrinsic vs. Extrinsic Hallucination Divergence Mechanics}
\label{fig:hallucination_divergence}
\end{figure}

Mitigating both intrinsic and extrinsic hallucinations requires an external validation architecture that separates evidence retrieval from text generation, subjecting each proposition to rigorous multi-signal factual verification.

\newpage
"""
    pages.append(p3)

    # Page 4
    p4 = r"""\section{Causes of AI Hallucination}
Hallucinatory behavior in modern generative architectures stems from multiple interacting technical limitations across pretraining, fine-tuning, and inference lifecycles:

\subsection{Dependence on Learned Parametric Statistical Patterns}
Large Language Models generate text based on statistical token associations rather than structured epistemological reasoning. If rare entities or spurious correlations appear during pretraining, the model reproduces them without verifying truthfulness.

\subsection{Lack of Dynamic Context and Grounding Evidence}
Standard parametric LLMs lack real-time access to living external knowledge repositories. When answering queries regarding recent developments or specialized corpora, the model relies on stale parameters, yielding plausible fabrications.

\subsection{Prompt Ambiguity and Underspecification}
Natural language user prompts frequently contain linguistic vagueness or underspecified constraints. Under high input entropy, the probabilistic decoder invents plausible-sounding details rather than requesting clarification.

\subsection{Exposure Bias and Autoregressive Error Accumulation}
During autoregressive generation, each token conditions on previously generated tokens. An early hallucinated token severely distorts subsequent probability distributions, cascading into widespread factual divergence.

\subsection{Decoding Strategy Vulnerabilities and Calibration Drift}
Stochastic decoding algorithms—such as nucleus sampling and temperature scaling—flatten probability distributions to boost creativity, inadvertently increasing the likelihood of sampling ungrounded tokens.

\newpage
"""
    pages.append(p4)

    # Page 5
    p5 = r"""\section{Retrieval-Augmented Generation (RAG)}
Retrieval-Augmented Generation (RAG) represents a transformative paradigm designed to ground generative language models in dynamic, external evidence repositories. Introduced to bridge the gap between static parametric weights and live factual knowledge, RAG shifts the architectural burden from memorization to evidence retrieval. Under the standard RAG paradigm, an incoming query $q$ is first routed to an external retrieval engine indexing a trusted knowledge corpus $D = \{d_1, d_2, \dots, d_N\}$.

The retriever identifies a subset of top-$k$ relevant documents $D_q \subset D$ exhibiting the highest lexical or semantic similarity to query $q$. The retrieved passages are subsequently combined with the user query into an augmented context prompt:
\begin{equation}
\text{Prompt} = \mathcal{T}(q, D_q) = [\,\text{System Instructions};\; \text{Context: } D_q;\; \text{Query: } q\,]
\end{equation}

\begin{figure}[H]
\centering
\imageplaceholder{4.2cm}{Figure 1.3: Retrieval-Augmented Generation Conceptual Framework}
\caption{Retrieval-Augmented Generation Conceptual Framework}
\label{fig:rag_framework}
\end{figure}

By explicitly providing authoritative context at inference time, RAG drastically reduces extrinsic hallucinations, ensures temporal currency, allows dynamic updates without retraining, and enables verifiable source attribution.

\newpage
"""
    pages.append(p5)

    # Page 6
    p6 = r"""\section{Semantic Similarity Search and Dense Vector Representations}
Traditional information retrieval systems rely heavily on lexical keyword matching algorithms, such as BM25. While computationally efficient, lexical approaches suffer from vocabulary mismatch: they fail when queries and documents utilize synonyms, paraphrased structures, or conceptually related terminology that share no identical lexical tokens.

Semantic similarity search resolves this limitation by mapping natural language text into continuous, high-dimensional dense vector spaces. Dense embedding models—such as Sentence Transformers (\texttt{all-MiniLM-L6-v2})—transform both user queries and reference document chunks into fixed-dimensional vectors:
\begin{equation}
\mathbf{v}_q = \mathcal{E}(q) \in \mathbb{R}^d, \quad \mathbf{v}_d = \mathcal{E}(d) \in \mathbb{R}^d
\end{equation}
Semantic relevance is then computed geometrically via cosine similarity:
\begin{equation}
\text{Sim}(\mathbf{v}_q, \mathbf{v}_d) = \frac{\mathbf{v}_q \cdot \mathbf{v}_d}{\|\mathbf{v}_q\| \|\mathbf{v}_d\|}
\end{equation}

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 1.4: High-Dimensional Semantic Embedding Vector Space and Cosine Proximity}
\caption{High-Dimensional Semantic Embedding Vector Space and Cosine Proximity}
\label{fig:semantic_embedding}
\end{figure}

Dense semantic search captures subtle conceptual meanings, enabling the retrieval engine to locate critical scientific evidence even when phrasing differs substantially from the query.

\newpage
"""
    pages.append(p6)

    # Page 7
    p7 = r"""\section{FAISS Vector Database and Indexing Principles}
As document corpora expand into tens of thousands or millions of text chunks, conducting brute-force pairwise cosine similarity comparisons across high-dimensional vectors becomes computationally intractable for real-time applications. To achieve sub-millisecond retrieval latencies, modern vector retrieval architectures incorporate specialized vector database engines, foremost among which is Facebook AI Similarity Search (FAISS).

FAISS provides highly optimized C++ implementations of dense vector indexing algorithms, offering native support for CPU vectorization (AVX-512) and GPU hardware acceleration. In this project, FAISS is employed to manage dense embeddings generated by the \texttt{all-MiniLM-L6-v2} transformer. Depending on accuracy and latency requirements, FAISS supports multiple indexing strategies:
\begin{itemize}[leftmargin=18pt,itemsep=3pt]
    \item \textbf{IndexFlatIP (Exact Inner Product):} Performs exact exhaustive maximum inner product search without loss of precision. With normalized unit vectors, inner product is mathematically identical to cosine similarity. This serves as our primary index for high-precision scientific benchmarks.
    \item \textbf{IndexIVFFlat (Inverted File Index):} Partitions the vector space into $k$-means Voronoi cells. Queries are compared only against centroids, restricting search to nearby clusters and drastically accelerating query execution over massive collections.
    \item \textbf{IndexHNSW (Hierarchical Navigable Small World):} Constructs a multi-layer proximity graph over vectors, achieving logarithmic search complexity with high recall.
\end{itemize}

By structuring document vectors into optimized FAISS indices, our system retrieves relevant evidence passages within milliseconds, supporting low-latency RAG workflows and robust claim verification.

\newpage
"""
    pages.append(p7)

    # Page 8
    p8 = r"""\section{Claim Verification, Motivation, and Basic Process}
While Retrieval-Augmented Generation significantly grounds language model outputs, RAG alone cannot guarantee complete factual fidelity. Generative models frequently misinterpret retrieved passages, synthesize unsupported extrapolate claims, or suffer from attention distraction when processing extensive contexts. Consequently, an autonomous post-generation claim verification mechanism is essential.

The motivation behind our verification framework is to provide a multi-layered, transparent safety net that inspects generated statements before they reach the user. Rather than relying on closed-source "LLM-as-a-judge" prompts—which suffer from circular hallucinations, sycophancy, and high API costs—our system executes an empirical, multi-signal verification process:
\begin{enumerate}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Atomic Claim Decomposition:} The generated response is parsed and split into discrete, self-contained atomic factual assertions using dependency tree analysis.
    \item \textbf{Multi-Source Evidence Retrieval:} For each claim, the hybrid retrieval engine executes parallel BM25 lexical and FAISS dense vector searches across external and indexed scientific repositories.
    \item \textbf{Cross-Encoder NLI Stance Classification:} Retrieved evidence passages are paired with each claim and evaluated using \texttt{cross-encoder/nli-deberta-v3-small} to classify the stance as \texttt{SUPPORTED}, \texttt{REFUTED}, or \texttt{UNCERTAIN}.
    \item \textbf{Uncertainty and Symbolic Rule Calibration:} The stance score is adjusted using token-level predictive entropy heuristics and regex-based symbolic contradiction rules.
    \item \textbf{Knowledge Graph Rendering:} Verified entities and relations are dynamically rendered in an interactive graph for transparent human auditing.
\end{enumerate}

\newpage
"""
    pages.append(p8)

    return "".join(pages)
