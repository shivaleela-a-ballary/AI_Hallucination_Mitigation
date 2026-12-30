# Chapter 3: Problem Definition (Pages 17 to 22) - Perfectly Tuned

def get_chapter3():
    pages = []

    # Page 17
    p17 = r"""\chapter{Problem Definition}

\section{Problem Statement and Industrial Context}
Large Language Models (LLMs) have achieved unprecedented performance in natural language processing tasks, demonstrating remarkable capabilities in text synthesis, summarization, and interactive conversational reasoning. However, when deployed in production enterprise environments, these models exhibit a fundamental, dangerous vulnerability: the generation of hallucinations. An AI hallucination occurs when an autoregressive language model produces syntactically fluent, grammatically flawless statements that are factually false, logically contradictory, or entirely unsubstantiated by real-world evidence.

In mission-critical domains—such as clinical healthcare, jurisprudence, financial advisory, and scientific research—unmitigated hallucinations produce catastrophic real-world consequences, including citing non-existent statutes, generating fabricated clinical drug interactions, or asserting fabricated historical data.

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 3.1: Problem Context and Industrial Impact of Unmitigated AI Hallucination}
\caption{Problem Context and Industrial Impact of Unmitigated AI Hallucination}
\label{fig:problem_context}
\end{figure}

The overarching problem addressed by this research is the lack of an automated, transparent, and computationally accessible multi-stage verification pipeline capable of detecting, quantifying, explaining, and mitigating hallucinations in LLM outputs in real time on standard consumer hardware without requiring model retraining.

\newpage
"""
    pages.append(p17)

    # Page 18
    p18 = r"""\section{Formal Research Problem and Mathematical Formulation}
Formally, let an autoregressive Large Language Model parameterized by weights $\theta$ be denoted as $G_\theta$. Given a user query $q \in \mathcal{Q}$, the model generates a text response $R \in \mathcal{R}$ according to its parametric probability distribution:
\begin{equation}
R = G_\theta(q) = (y_1, y_2, \dots, y_T), \quad y_t \sim P(y_t \mid y_{<t}, q; \theta)
\end{equation}
The response $R$ can be decomposed into a set of $m$ discrete, atomic factual propositions $C = \{c_1, c_2, \dots, c_m\}$. Furthermore, let $\mathcal{K} = \{d_1, d_2, \dots, d_N\}$ denote an authoritative external knowledge repository. The objective is to define an optimal verification mapping $\mathcal{V}: (c_i, \mathcal{K}) \rightarrow \{\text{SUPPORTED}, \text{REFUTED}, \text{UNCERTAIN}\}$ such that factual veracity is correctly adjudicated with maximum Macro-F1 score and minimum latency.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|X|l|}
\hline
\textbf{High-Stakes Domain} & \textbf{Observed Hallucination Failure Mode} & \textbf{Severity Level} \\
\hline
Clinical Medicine & Fabricated contraindications, incorrect drug dosages & Critical \\
Legal Jurisprudence & Fabricated case citations, non-existent statutes & Critical \\
Financial Services & Hallucinated revenue figures, swapped fiscal dates & High \\
Scientific Research & Fabricated citations, synthetic experimental results & High \\
Academic Education & Generating misleading historical narratives & Moderate \\
\hline
\end{tabularx}
\caption{Real-World Risks and Failure Modes in High-Stakes LLM Deployments}
\label{tab:real_world_risks}
\end{table}

\newpage
"""
    pages.append(p18)

    # Page 19
    p19 = r"""\subsection{Study Hypotheses Formulation and Statistical Criteria}
To rigorously guide empirical investigation, this dissertation formulates three formal research hypotheses:
\begin{itemize}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Hypothesis H1 (Granularity):} Decomposing responses into atomic propositions $c_i$ prior to NLI verification yields statistically superior accuracy compared to passage-level evaluation.
    \item \textbf{Hypothesis H2 (Hybrid Retrieval):} Combining sparse search (BM25) and dense search (FAISS) via RRF ($k_0 = 60$) achieves significantly higher Top-$k$ evidence recall.
    \item \textbf{Hypothesis H3 (Uncertainty):} Integrating token uncertainty heuristics into stance decisions prevents false binary classifications on under-evidenced claims.
\end{itemize}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Symbol} & \textbf{Definition} & \textbf{Operational Meaning} \\
\hline
$q \in \mathcal{Q}$ & Query string & User-submitted natural language question \\
$G_\theta$ & LLM weights $\theta$ & Generative foundation model \\
$R \in \mathcal{R}$ & Response text & Autoregressive generated output text \\
$c_i \in C$ & Atomic claim & Discrete factual assertion extracted from $R$ \\
$\mathcal{K}$ & Corpus & Indexed repository of verified evidence \\
$\mathcal{V}(c_i, \mathcal{K})$ & Verifier & Stance classification mapping \\
\hline
\end{tabularx}
\caption{Mathematical Notation and Formal Variable Definitions}
\label{tab:math_notation}
\end{table}

\begin{figure}[H]
\centering
\imageplaceholder{2.6cm}{Figure 3.2: Formal Mathematical Model of Evidence-Grounded Claim Verification}
\caption{Formal Mathematical Model of Evidence-Grounded Claim Verification}
\label{fig:math_model}
\end{figure}

\newpage
"""
    pages.append(p19)

    # Page 20
    p20 = r"""\section{Objectives of the Proposed Project}
The primary objective of this project is to architect, develop, optimize, and evaluate an evidence-grounded AI Hallucination Mitigation System:
\begin{itemize}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{To Mitigate Extrinsic and Intrinsic Hallucination:} Pre-generation grounding combined with post-generation claim verification.
    \item \textbf{To Implement Multi-Source Hybrid RAG with RRF:} Integrating SciFact, Wikipedia, and Semantic Scholar via parallel BM25 and FAISS dense vector search ($k_0 = 60$).
    \item \textbf{To Perform Semantic Similarity Search:} Transforming passages into dense vectors using \texttt{all-MiniLM-L6-v2} for sub-millisecond retrieval.
    \item \textbf{To Validate Claims Using SciFact Corpus:} Cross-encoder NLI, token uncertainty, and symbolic rules classifying claims into \texttt{SUPPORTED}, \texttt{REFUTED}, or \texttt{UNCERTAIN}.
\end{itemize}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|l|}
\hline
\textbf{Target Metric} & \textbf{Baseline Target} & \textbf{Achieved Target} \\
\hline
Evidence Recall@5 & $> 0.750$ & 0.783 (Hybrid) / 0.763 (RRF) \\
Evidence Recall@10 & $> 0.800$ & 0.850 (Hybrid) / 0.847 (RRF) \\
Stance Macro-F1 & $> 0.350$ & 0.378 (Proposed) / 0.459 (Dense RAG) \\
Single Claim Latency & $< 1.000$s & 0.458s average \\
\hline
\end{tabularx}
\caption{Measurable Project Objectives and Performance Targets}
\label{tab:project_targets}
\end{table}

\begin{figure}[H]
\centering
\imageplaceholder{2.6cm}{Figure 3.3: Overview of Proposed Multi-Stage Mitigation Objectives}
\caption{Overview of Proposed Multi-Stage Mitigation Objectives}
\label{fig:objectives_overview}
\end{figure}

\newpage
"""
    pages.append(p20)

    # Page 21
    p21 = r"""\section{Key Advantages and System Deliverables}
The proposed AI Hallucination Mitigation System provides several critical technological advantages over existing commercial and academic solutions:
\begin{itemize}[leftmargin=18pt,itemsep=2pt]
    \item \textbf{Zero Model Retraining Overhead:} Functions as a plug-and-play middleware and post-generation auditor wrapping around existing foundational LLMs with zero weight updates.
    \item \textbf{Consumer Hardware Accessibility:} Optimized for standard CPU hardware with lightweight models, achieving sub-500ms inference without expensive enterprise GPUs.
    \item \textbf{Multi-Signal Consensus Explainability:} Replaces opaque verdicts with mathematical consensus across cross-encoder NLI, dense cosine similarity, token perplexity, and symbolic rule filters.
    \item \textbf{Granular Forensic Diagnostics:} Categorizes detected factual discrepancies across a standardized catalog of 12 linguistic and empirical distortion patterns.
\end{itemize}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Hypothesis} & \textbf{Evaluation Comparison} & \textbf{Primary Target Metric} \\
\hline
H1 (Decomposition) & Full Framework vs. Without Decomp & Macro-F1 / McNemar Significance ($p < 0.05$) \\
H2 (Hybrid RRF) & Hybrid + RRF vs. Dense / BM25 & Evidence Recall@5 and Recall@10 \\
H3 (Uncertainty) & Full Framework vs. Without Uncertainty & Macro-F1 across 3-way stance classes \\
\hline
\end{tabularx}
\caption{Definition of Formal Evaluation Hypotheses (H1, H2, H3)}
\label{tab:hypotheses_def}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|}
\hline
\textbf{Statistical Test} & \textbf{Target Comparison} & \textbf{Significance Threshold} \\
\hline
McNemar's Test & Paired classification correctness & $\chi^2$ with continuity correction, $p < 0.05$ \\
Paired $t$-Test & Latency and throughput comparisons & Two-tailed test, $\alpha = 0.05$ \\
Bootstrap Sampling & Confidence intervals on Recall@$k$ & 1,000 bootstrap iterations, 95\% CI \\
\hline
\end{tabularx}
\caption{Statistical Testing Framework and Significance Thresholds}
\label{tab:stat_framework}
\end{table}

\newpage
"""
    pages.append(p21)

    # Page 22
    p22 = r"""\section{Scope and Boundary Conditions}
To maintain rigorous methodological precision, the scope and operational boundaries of this project are explicitly defined across linguistics, knowledge repositories, and hardware boundaries.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|l|}
\hline
\textbf{Capability} & \textbf{Conventional Solutions} & \textbf{Proposed Framework} \\
\hline
Verification Method & Monolithic LLM-as-a-judge & Cross-encoder NLI + Multi-signal ensemble \\
Hardware Cost & High (Cloud GPU / API tokens) & Low (Consumer CPU inference) \\
Explainability & Text rationale only & Interactive Knowledge Graph + 12 Patterns \\
Offline Operation & Impossible (Requires cloud APIs) & Supported (Local FAISS + Cached models) \\
\hline
\end{tabularx}
\caption{Comparison of Proposed Framework Deliverables vs. Conventional Solutions}
\label{tab:deliverables_comp}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|X|}
\hline
\textbf{Boundary Parameter} & \textbf{Specification} \\
\hline
Supported File Formats & PDF, TXT, MD, CSV, DOCX (up to 25MB per document) \\
Supported Token Lengths & Up to 512 tokens per chunk, 50-token recursive overlap \\
Verification Stances & 3-way mutual exclusivity: SUPPORTED, REFUTED, UNCERTAIN \\
Database Fallback & Automatic zero-config fallback to thread-safe in-memory store \\
\hline
\end{tabularx}
\caption{System Operational Boundaries and Assumptions}
\label{tab:operational_boundaries}
\end{table}

These operational parameters guarantee transparent and reproducible evaluation bounds across all tests.

\newpage
"""
    pages.append(p22)

    return "".join(pages)
