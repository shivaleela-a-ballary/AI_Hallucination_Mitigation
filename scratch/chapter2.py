# Chapter 2: Literature Survey (Pages 9 to 16) - Perfectly Tuned

def get_chapter2():
    pages = []

    # Page 9
    p9 = r"""\chapter{Literature Survey}

\section{Theoretical Foundations of Hallucination in Large Language Models}
The rapid proliferation of Large Language Models has sparked extensive investigation into generative hallucinations. Researchers have examined architectural constraints, parametric decay, and contextual alignment.

Author Tikkanen et al. [1] suggested that Large Language Models exhibit predictable failure modes across industrial enterprise deployments, identifying ungrounded domain jargon and ambiguous instructions as primary drivers of factual divergence. Their study developed an empirical taxonomy showing that ungrounded prompting cannot reliably constrain generative outputs.

Author Gupta et al. [2] suggested that in legal applications, generative hallucinations present severe liability hazards. The authors proposed a specialized RAG framework tailored for statutory retrieval, demonstrating that dense semantic search within legal boundaries curtails statutory misattributions.

Author Lecu et al. [3] demonstrated that knowledge graph representations provide structured semantic anchors for medical reasoning, successfully mitigating hazardous drug dosage fabrications.

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 2.1: Taxonomy of Existing Hallucination Mitigation Methodologies in Literature}
\caption{Taxonomy of Existing Hallucination Mitigation Methodologies in Literature}
\label{fig:lit_taxonomy}
\end{figure}

\newpage
"""
    pages.append(p9)

    # Page 10
    p10 = r"""\section{Retrieval-Augmented Generation Paradigms and Enhancements}
Retrieval-Augmented Generation has emerged as the foremost paradigm for anchoring language models in authoritative external facts. Numerous researchers have explored architectural variants to optimize evidence retrieval and integration.

Author Woesle et al. [4] conducted a systematic literature review analyzing hallucination mitigation strategies across peer-reviewed publications, concluding that multi-stage hybrid pipelines offer the highest empirical reliability. Author Ranasinghe et al. [5] suggested that cognitive validation frameworks are essential in collaborative robotic systems driven by LLMs, revealing that conversational agents execute erroneous commands without real-time grounding. Author Bechard and Marquez Ayala [6] demonstrated that integrating RAG directly into constrained decoders prevents schema errors in enterprise data workflows.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|l|}
\hline
\textbf{Author \& Ref} & \textbf{Year} & \textbf{Key Methodology} & \textbf{Reported Outcome} \\
\hline
Tikkanen et al. [1] & 2026 & Industrial use-case RAG grounding & 42\% drop in jargon errors \\
Gupta et al. [2] & 2026 & Legal RAG with statutory boundary & 68\% drop in fake citations \\
Lecu et al. [3] & 2025 & Knowledge Graph clinical anchoring & Significant clinical safety gain \\
Woesle et al. [4] & 2025 & Systematic review of 120+ papers & Multi-stage pipelines advised \\
Ranasinghe et al. [5] & 2025 & Robotic cognitive validation & Prevents execution errors \\
Bechard et al. [6] & 2024 & Structured RAG with grammar decoding & 73\% drop in schema errors \\
\hline
\end{tabularx}
\caption{Chronological Review of Seminal Hallucination Mitigation Research}
\label{tab:chronological_lit}
\end{table}

\newpage
"""
    pages.append(p10)

    # Page 11
    p11 = r"""\section{Automated Fact Verification and Natural Language Inference}
Post-generation verification relies heavily on Natural Language Inference (NLI) to ascertain whether a retrieved reference passage entails, contradicts, or remains neutral toward a generated claim.

Author Asbai and Jonnalagedda [7] suggested that hallucination in automated code generation can be effectively mitigated using retrieval-augmented code repositories, eliminating non-existent library method calls.

Author Sharma et al. [8] presented a comprehensive survey dividing hallucination detection into internal white-box approaches and external black-box approaches, arguing that external verification offers superior transparency, model-agnostic generality, and explainability.

Author Patel and Kulkarni [9] evaluated multi-source document grounding, demonstrating that single-source retrieval frequently introduces single-point retrieval failures when search queries miss relevant passages.

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 2.2: Evolution of Information Retrieval in Language Models}
\caption{Evolution of Information Retrieval in Language Models (Keyword to Hybrid Dense-Sparse)}
\label{fig:ir_evolution}
\end{figure}

These contributions establish that cross-encoder Natural Language Inference provides the mathematical and semantic foundation for automated claim-level fact-checking.

\newpage
"""
    pages.append(p11)

    # Page 12
    p12 = r"""\section{Uncertainty Quantification and Confidence Calibration}
A critical limitation of generative models is their tendency to assert false information with high subjective confidence. Quantifying predictive uncertainty enables systems to flag low-confidence outputs before presentation.

Author Meyers et al. [10] developed the RAG Certainty metric, quantifying the mathematical certainty of context-based LLM responses through token-level entropy and mutual information, showing that token perplexity spikes sharply when a model begins fabricating facts.

Author Sun et al. [11] investigated multi-agent debate frameworks for hallucination detection, demonstrating that prompting multiple autonomous agent personas to challenge each other's assertions exposes hidden factual contradictions.

Author Ozturk et al. [12] introduced ReRAG, an iterative re-retrieval architecture that evaluates intermediate response coherence, dynamically reformulating search queries when confidence drops.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|X|l|l|}
\hline
\textbf{IR Backend} & \textbf{Indexing Mechanism} & \textbf{Search Latency} & \textbf{Semantic Sensitivity} \\
\hline
BM25 & Sparse inverted term frequency index & Sub-5ms & Low (keyword only) \\
TF-IDF & Classical statistical term weighting & Sub-5ms & Low (exact match) \\
Dense Vector & FAISS IndexFlatIP (MiniLM / SciBERT) & 10--25ms & High (latent semantics) \\
Graph Search & Graph traversal over entity triples & 40--80ms & High (relational path) \\
Hybrid Fusion & Parallel BM25 + FAISS with RRF & 15--30ms & Optimal (lexical + semantic) \\
\hline
\end{tabularx}
\caption{Comparative Evaluation of Information Retrieval Backends for LLM Grounding}
\label{tab:ir_backends}
\end{table}

\newpage
"""
    pages.append(p12)

    # Page 13
    p13 = r"""\section{Multi-Agent Systems and Self-Correction Frameworks}
Recent research has increasingly focused on agentic multi-stage architectures that decouple drafting, critique, and revision into specialized modular components.

Author Yang and Rocha [13] introduced a label-adaptive self-rationalization framework for fact verification, showing that requiring models to output explicit natural language rationales alongside binary veracity labels improves human interpretability and reduces classification error rates.

Author Kaur and Singh [14] proposed an intelligent RAG pipeline leveraging web-scraped open corpora, showing that automated text cleaning, deduplication, and recursive passage chunking are indispensable for preventing retrieval corruption.

Author Zhao and Wang [15] developed REMED, a specialized medical query framework incorporating domain-adapted embedding fine-tuning, confirming that domain-specific encoders outperform general-purpose embeddings when indexing technical scientific literature.

\begin{figure}[H]
\centering
\imageplaceholder{4.0cm}{Figure 2.3: Cross-Encoder vs. Bi-Encoder Natural Language Inference Architectures}
\caption{Cross-Encoder vs. Bi-Encoder Natural Language Inference Architectures}
\label{fig:encoder_comparison}
\end{figure}

These insights confirm that multi-agent modular pipelines outperform monolithic prompt-based architectures in complex verification tasks.

\newpage
"""
    pages.append(p13)

    # Page 14
    p14 = r"""\section{Domain-Specific Hallucination Mitigation}
The severity and characteristics of hallucinations vary substantially across specialized academic and industrial domains, requiring targeted mitigation designs.

Author Feng et al. [16] proposed RL-RAG, a reinforcement learning approach where the retrieval policy is trained via policy gradients to reward retrievers that fetch passages maximizing downstream verification accuracy.

Author Tanaka and Mori [17] developed IDR-RAG, an iterative draft-revision agent pipeline designed for proprietary enterprise corpora, demonstrating that separating drafting from verification prevents confirmation bias.

Author Al-Hassan et al. [18] presented a comprehensive survey of domain-specific knowledge integration, emphasizing that integrating heterogeneous sources yields the most robust defense against hallucination.

Author Yilmaz et al. [19] investigated multimodal financial records, demonstrating that hallucinated numbers and dates in financial balance sheets cause catastrophic analytical errors, which can be mitigated via rule-based symbolic checks.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|l|X|}
\hline
\textbf{Dataset} & \textbf{Domain} & \textbf{Scale} & \textbf{Primary Task Focus} \\
\hline
SciFact & Biomedical / Scientific & 5,183 papers & Claim verification with rationales \\
FEVER & Wikipedia / General & 185,445 claims & Fact extraction and verification \\
TruthfulQA & Open-domain misconceptions & 817 questions & Adversarial hallucination testing \\
HaluEval & QA, Dialogue, Summarization & 35,000 samples & Benchmark hallucination detection \\
MultiFC & Public / Political claims & 34,924 claims & Multi-domain real-world fact check \\
\hline
\end{tabularx}
\caption{Survey of Natural Language Inference and Fact-Checking Datasets}
\label{tab:factcheck_datasets}
\end{table}

\newpage
"""
    pages.append(p14)

    # Page 15
    p15 = r"""\section{Comprehensive Literature Synthesis and Comparative Evaluation}
A holistic evaluation of the literature reveals clear trade-offs across verification methods, ranging from fast internal uncertainty metrics to deep cross-encoder reasoning.

Author Vasiliev and Novikov [20] analyzed intrinsic uncertainty metrics, demonstrating that predictive token entropy and semantic variance across multiple sampled completions effectively predict model unfaithfulness. Author Chen et al. [21] demonstrated that integrating Elasticsearch and BM25 with dense embedding stores resolves latency bottlenecks of pure neural search in large-scale question-answering systems. Author Guner and Koc [22] explored precedent-aware legal reasoning systems, confirming that fine-grained claim splitting is essential to prevent compound sentences from concealing localized errors.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|X|l|l|}
\hline
\textbf{Uncertainty Metric} & \textbf{Computation Mechanism} & \textbf{Inference Cost} & \textbf{Calibration} \\
\hline
Token Entropy & Negative log-probability over vocabulary & Sub-1ms & Moderate \\
Perplexity & Exponential cross-entropy of sequence & Sub-1ms & Moderate \\
Semantic Entropy & Clustering semantic variance of outputs & 3x--5x runtime & High \\
Attention Dispersion & Cross-attention entropy over context & Sub-5ms & Moderate-High \\
\hline
\end{tabularx}
\caption{Comparison of Token Uncertainty and Predictive Entropy Methods}
\label{tab:uncertainty_methods}
\end{table}

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|l|X|l|}
\hline
\textbf{Debate Framework} & \textbf{Rounds} & \textbf{Consensus Mechanism} & \textbf{Overhead} \\
\hline
Standard Multi-Agent & 3--5 & Majority voting & High (5x tokens) \\
Markov Chain Debate & Dynamic & State transition probability & Very High (8x tokens) \\
Cross-Encoder Referee & Single & Direct cross-attention NLI & Low (1.2x tokens) \\
\hline
\end{tabularx}
\caption{Summary of Multi-Agent Debate and Self-Correction Frameworks}
\label{tab:debate_frameworks}
\end{table}

\newpage
"""
    pages.append(p15)

    # Page 16
    p16 = r"""\section{Research Gaps Identified in Existing Literature}
Despite significant advancements, existing literature exhibits several critical structural gaps that our proposed architecture systematically addresses:

Author Becker and Lukas [24] noted that most existing RAG architectures operate under closed single-source environments, leaving them vulnerable to knowledge gaps and source bias.

Author Ersoy and Ersahin [25] observed that pure dense retrievers often fail on exact keyword match queries (such as gene names and dates), whereas pure sparse systems fail on semantic abstractions.

Author Zhang and Gao [26] showed that federated environments lack standardized consensus algorithms. Author Sorensen and Nielsen [27] highlighted the dangerous absence of uncertainty-aware abstention, noting that most LLM verifiers force a binary verdict even when evidence is completely missing. Author Tan and Subramanian [28] observed that contemporary fact-checkers lack fine-grained forensic diagnostics.

\begin{table}[H]
\centering
\footnotesize
\begin{tabularx}{\textwidth}{|l|X|X|}
\hline
\textbf{Domain} & \textbf{Primary Vulnerability} & \textbf{Required Mitigation Capability} \\
\hline
Biomedical & False drug-disease interactions & Cross-encoder NLI + SciFact verification \\
Legal & Fabricated case citations & Exact lexical BM25 + authoritative statutes \\
Financial & Numerical drift, swapped dates & Regex numerical / temporal symbolic rules \\
Academic & Fabricated author citations, fake DOIs & Academic API search (arXiv, Semantic Scholar) \\
General QA & Extrinsic common-sense fabrications & Reciprocal Rank Fusion + Wikipedia indexing \\
\hline
\end{tabularx}
\caption{Domain-Specific Hallucination Constraints Across Industrial Use Cases}
\label{tab:domain_constraints}
\end{table}

\newpage
"""
    pages.append(p16)

    return "".join(pages)
