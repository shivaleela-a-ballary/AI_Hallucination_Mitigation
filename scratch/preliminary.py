# Preliminary pages for AI Hallucination Mitigation Report

def get_preliminary():
    return r"""\documentclass[12pt,a4paper,oneside]{report}

% =========================================================
% 1. MARGINS AND PAGE GEOMETRY (VTU SPECIFICATIONS)
% Top: 1.9 cm, Bottom: 1.9 cm, Left: 3.17 cm, Right: 2.25 cm
% =========================================================
\usepackage[
  a4paper,
  top=1.9cm,
  bottom=1.9cm,
  left=3.17cm,
  right=2.25cm,
  headheight=15pt,
  headsep=0.6cm,
  footskip=0.8cm
]{geometry}

% =========================================================
% 2. TYPOGRAPHY AND SPACING (TIMES NEW ROMAN, 12pt, 1.5 SPACING)
% =========================================================
\usepackage[utf8]{inputenc}
\usepackage{newtxtext,newtxmath}
\usepackage{setspace}
\setstretch{1.5}
\setlength{\parskip}{10pt}
\setlength{\parindent}{0pt}

% =========================================================
% 3. ESSENTIAL PACKAGES
% =========================================================
\usepackage{amsmath,amsfonts}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{float}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{cite}
\usepackage{xcolor}
\usepackage[hidelinks,bookmarks=true,bookmarksnumbered=true]{hyperref}

\definecolor{linecolor}{RGB}{128, 0, 0}

% =========================================================
% 4. CUSTOM PLACEHOLDERS (RESERVED IMAGE & LOGO SPACES)
% =========================================================
\newcommand{\imageplaceholder}[2]{
    \begin{center}
    \setlength{\fboxsep}{8pt}
    \setlength{\fboxrule}{0.8pt}
    \fbox{
        \begin{minipage}[c][#1][c]{0.92\textwidth}
        \centering
        \vspace*{\fill}
        {\color{gray!80}\textbf{[ Blank Space Reserved for Image / Screenshot ]}}\\[0.22cm]
        {\small \textit{#2}}\\[0.18cm]
        {\footnotesize \texttt{\% Replace this box with: \textbackslash includegraphics[width=0.92\textbackslash textwidth]\{image\_filename\}}}
        \vspace*{\fill}
        \end{minipage}
    }
    \end{center}
}

\newcommand{\logoplaceholder}[2]{
    \begin{center}
    \setlength{\fboxsep}{6pt}
    \setlength{\fboxrule}{0.6pt}
    \fbox{
        \begin{minipage}[c][#1][c]{4.2cm}
        \centering
        \vspace*{\fill}
        {\color{gray!70}\textbf{[ #2 ]}}\\[0.12cm]
        {\tiny \texttt{\textbackslash includegraphics[width=3.2cm]\{logo\_file\}}}
        \vspace*{\fill}
        \end{minipage}
    }
    \end{center}
}

% =========================================================
% 5. HEADER AND FOOTER CONFIGURATION (10pt BOLD + COLORED RULES)
% Header: AI Hallucination Mitigation (Right, 10pt Bold) + Line
% Footer: Dept. of Computer Science & Engineering, JCER, Belagavi (Left) + Page No (Right) + Line
% =========================================================
\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\fontsize{10pt}{12pt}\selectfont\textbf{AI Hallucination Mitigation}}
\fancyfoot[L]{\fontsize{10pt}{12pt}\selectfont\textbf{Dept. of Computer Science \& Engineering, JCER, Belagavi}}
\fancyfoot[R]{\fontsize{10pt}{12pt}\selectfont\textbf{\thepage}}

\renewcommand{\headrulewidth}{1.5pt}
\renewcommand{\headrule}{{\color{linecolor}\hrule width\headwidth height 1.5pt}}
\renewcommand{\footrulewidth}{1.5pt}
\renewcommand{\footrule}{{\color{linecolor}\hrule width\headwidth height 1.5pt\vskip 4pt}}

\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyhead[R]{\fontsize{10pt}{12pt}\selectfont\textbf{AI Hallucination Mitigation}}%
  \fancyfoot[L]{\fontsize{10pt}{12pt}\selectfont\textbf{Dept. of Computer Science \& Engineering, JCER, Belagavi}}%
  \fancyfoot[R]{\fontsize{10pt}{12pt}\selectfont\textbf{\thepage}}%
  \renewcommand{\headrulewidth}{1.5pt}%
  \renewcommand{\headrule}{{\color{linecolor}\hrule width\headwidth height 1.5pt}}%
  \renewcommand{\footrulewidth}{1.5pt}%
  \renewcommand{\footrule}{{\color{linecolor}\hrule width\headwidth height 1.5pt\vskip 4pt}}%
}

% =========================================================
% 6. CHAPTER AND SECTION HEADING SIZES (VTU TEMPLATE)
% Chapter No: 16pt Bold, Chapter Title: 18pt Bold Centered
% Section: 16pt Bold, Subsection: 14pt Bold, Sub-subsection: 12pt Bold
% =========================================================
\titleformat{\chapter}[DISPLAY]
  {\normalfont\bfseries}
  {\fontsize{16pt}{20pt}\selectfont CHAPTER-\thechapter}
  {4pt}
  {\centering\fontsize{18pt}{22pt}\selectfont\uppercase}
\titlespacing*{\chapter}{0pt}{-10pt}{12pt}

\titleformat{name=\chapter,numberless}[BLOCK]
  {\normalfont\bfseries\centering}
  {}{0pt}{\fontsize{18pt}{22pt}\selectfont\uppercase}
\titlespacing*{name=\chapter,numberless}{0pt}{-10pt}{12pt}

\titleformat{\section}
  {\normalfont\fontsize{16pt}{20pt}\bfseries}
  {\thesection}{1em}{}
\titlespacing*{\section}{0pt}{10pt}{4pt}

\titleformat{\subsection}
  {\normalfont\fontsize{14pt}{18pt}\bfseries}
  {\thesubsection}{1em}{}
\titlespacing*{\subsection}{0pt}{8pt}{3pt}

\titleformat{\subsubsection}
  {\normalfont\fontsize{12pt}{16pt}\bfseries}
  {\thesubsubsection}{1em}{}
\titlespacing*{\subsubsection}{0pt}{6pt}{2pt}

\begin{document}

% =========================================================
% COVER / TITLE PAGE
% =========================================================
\begin{titlepage}
\begin{center}

{\Large \textbf{VISVESVARAYA TECHNOLOGICAL UNIVERSITY}}\\
{\small \textbf{“Jnana Sangama”, Belagavi -- 590018, Karnataka, India}}\\[0.25cm]

\logoplaceholder{2.5cm}{VTU Emblem / Logo}

\vspace{0.15cm}
{\large A Project Report on}\\[0.15cm]
{\LARGE \textbf{AI HALLUCINATION MITIGATION:}}\\[0.15cm]
{\large \textbf{A Multi-Stage Framework for Large Language Model Hallucination Detection and Mitigation Using Hybrid Retrieval and Evidence Verification}}\\[0.30cm]

{\textit{Submitted in partial fulfillment of the requirements for the award of the degree of}}\\[0.15cm]
{\large \textbf{BACHELOR OF ENGINEERING}}\\[0.1cm]
{\large \textbf{IN}}\\[0.1cm]
{\large \textbf{COMPUTER SCIENCE AND ENGINEERING}}\\[0.30cm]

\textbf{Submitted by}\\[0.15cm]
\begin{table}[H]
\centering
\begin{tabular}{ll}
\textbf{Rani Sankanur} & \textbf{2JR23CS076} \\
\textbf{Shashidhar Kammar} & \textbf{2JR23CS091} \\
\textbf{Shivaleela Ballari} & \textbf{2JR23CS093} \\
\textbf{Sandesh Bhivashe} & \textbf{2JR24CS407} \\
\end{tabular}
\end{table}

\vspace{0.15cm}
\textbf{Under the Guidance of}\\[0.15cm]
{\textbf{Dr. Anand Gudnavar} \textit{and} \textbf{Prof. Shaila}}\\
{\small Associate Professors, Department of Computer Science \& Engineering}\\[0.15cm]
{\textbf{Subject Code: BCS786}}\\[0.25cm]

\logoplaceholder{2.2cm}{College (JGI / JCER) Logo}

\vspace{0.15cm}
{\textbf{Department of Computer Science \& Engineering}}\\[0.1cm]
{\large \textbf{JAIN COLLEGE OF ENGINEERING \& RESEARCH, BELAGAVI}}\\[0.1cm]
{\footnotesize (Approved by AICTE, New Delhi, Affiliated to VTU Belagavi \& Recognized by Govt. of Karnataka)}\\[0.1cm]
{\footnotesize NBA Accredited Programs ECE \& ME}\\[0.15cm]
{\textbf{Academic Year 2025 -- 2026}}

\end{center}
\end{titlepage}

% =========================================================
% PRELIMINARY PAGES (ROMAN NUMBERING)
% =========================================================
\pagenumbering{roman}
\setcounter{page}{1}

% ---------------------------------------------------------
% CERTIFICATE
% ---------------------------------------------------------
\begin{center}
{\large \textbf{JAIN COLLEGE OF ENGINEERING \& RESEARCH, BELAGAVI}}\\[0.1cm]
{\small (Approved by AICTE, New Delhi, Affiliated to VTU Belagavi \& Recognized by Govt. of Karnataka)}\\[0.1cm]
{\textbf{Department of Computer Science \& Engineering}}\\[0.25cm]

\logoplaceholder{1.8cm}{JGI Logo}

\vspace{0.15cm}
{\Large \textbf{CERTIFICATE}}\\[0.35cm]
\end{center}

\noindent This is to certify that the project report entitled \textbf{“AI Hallucination Mitigation: A Multi-Stage Framework for Large Language Model Hallucination Detection and Mitigation Using Hybrid Retrieval and Evidence Verification”} is a bonafide work carried out by \textbf{Rani Sankanur (2JR23CS076)}, \textbf{Shashidhar Kammar (2JR23CS091)}, \textbf{Shivaleela Ballari (2JR23CS093)}, and \textbf{Sandesh Bhivashe (2JR24CS407)} in partial fulfillment of the requirements for the VII Semester of Bachelor of Engineering in Computer Science \& Engineering of the Visvesvaraya Technological University, Belagavi, during the academic year 2025--2026. It is witnessed that all corrections and suggestions indicated have been incorporated in the report.

\noindent The report has been approved as it satisfies all the academic requirements in respect of the project report prescribed for the said degree.

\vspace{1.8cm}
\noindent
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}ccc}
\rule{4cm}{0.4pt} & \rule{4cm}{0.4pt} & \rule{4cm}{0.4pt} \\
\textbf{Dr. Anand Gudnavar} & \textbf{Dr. Pritam Dhumale} & \textbf{Dr. S. V. Gorabal} \\
Project Guide & Head of Department & Principal \& Director \\
\end{tabular*}

\vspace{1.2cm}
\noindent \textbf{Name of the External Examiners:} \hfill \textbf{Signature with Date:}\\[0.3cm]
1. \rule{7cm}{0.4pt} \hfill \rule{4cm}{0.4pt} \\[0.3cm]
2. \rule{7cm}{0.4pt} \hfill \rule{4cm}{0.4pt}

\newpage

% ---------------------------------------------------------
% DECLARATION (PAGE i)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{DECLARATION}}\\[0.5cm]
\end{center}

\noindent We, the members of the project team, studying in the VII semester of Bachelor of Engineering in Computer Science \& Engineering, Jain College of Engineering and Research, Belagavi, hereby declare that the entire project work entitled \textbf{“AI Hallucination Mitigation: A Multi-Stage Framework for Large Language Model Hallucination Detection and Mitigation Using Hybrid Retrieval and Evidence Verification”} has been carried out by us independently under the guidance of \textbf{Prof. Shaila} and \textbf{Dr. Anand Gudnavar}, Associate Professors, Department of Computer Science \& Engineering, Jain College of Engineering and Research.

\noindent This project work is submitted to the Visvesvaraya Technological University, Belagavi, in partial fulfillment of the requirement for the award of the degree of Bachelor of Engineering in Computer Science \& Engineering during the academic year 2025--2026.

\noindent We further declare that this dissertation has not been submitted previously for the award of any other degree or diploma to this or any other institution or university.

\vspace{1.0cm}
\noindent \textbf{Date:} \rule{4cm}{0.4pt} \hfill \textbf{Place:} Belagavi\\[0.8cm]

\begin{table}[H]
\centering
\begin{tabularx}{\textwidth}{|c|X|c|X|}
\hline
\textbf{Sl. No.} & \textbf{Name of the Students} & \textbf{USN} & \textbf{Signature} \\
\hline
1. & Rani Sankanur & 2JR23CS076 & \\
\hline
2. & Shashidhar Kammar & 2JR23CS091 & \\
\hline
3. & Shivaleela Ballari & 2JR23CS093 & \\
\hline
4. & Sandesh Bhivashe & 2JR24CS407 & \\
\hline
\end{tabularx}
\end{table}

\newpage

% ---------------------------------------------------------
% ACKNOWLEDGEMENT (PAGE ii)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{ACKNOWLEDGEMENT}}\\[0.5cm]
\end{center}

\noindent The satisfaction that accompanies the successful completion of any task would be incomplete without the mention of people who made it possible and whose constant guidance and encouragement crowned our efforts with success. We consider it our distinct privilege to express our voice of gratitude and respect to all those who guided and inspired us in the completion of this project.

\noindent First and foremost, we ought to pay due regards to our renowned institution, \textbf{Jain College of Engineering \& Research, Belagavi}, which provided us a platform and an opportunity for carrying out this project work.

\noindent Our sincere gratitude to our beloved Principal and Director, \textbf{Dr. S. V. Gorabal}, for providing an ideal atmosphere and facilities to pursue our objectives under his able administration.

\noindent We are also thankful to \textbf{Dr. Virupaxi B. Dalal}, Dean Academics, who has given valuable suggestions during the work along with his moral support and encouragement.

\noindent We are thankful to \textbf{Dr. Pritam Dhumale}, Head of the Department of Computer Science \& Engineering, for motivating us and allowing us to use the computing facilities of the department to complete this project successfully.

\noindent We express our sincere thanks to \textbf{Prof. Abhilasha J.} and \textbf{Prof. Sukhada Inamdar}, Project Coordinators, for having supported the work related to this project. Their contributions and technical support in preparing this report are greatly acknowledged.

\noindent We express our sincere thanks to our guides, \textbf{Dr. Anand Gudnavar} and \textbf{Prof. Shaila}, Associate Professors, Department of Computer Science \& Engineering, and co-author \textbf{Prof. Manasi M. Shahapurkar}, for their constant co-operation, support, and valuable suggestions throughout this work.

\noindent We would like to thank our parents for their constant moral support throughout the completion of this project. Finally, last but not least, we extend our deep sense of gratitude to our friends who always inspired and encouraged us throughout our endeavor.

\vspace{1.0cm}
\noindent
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}ll}
\textbf{Rani Sankanur} & \textbf{Shashidhar Kammar} \\
\textbf{Shivaleela Ballari} & \textbf{Sandesh Bhivashe} \\
\end{tabular*}

\newpage

% ---------------------------------------------------------
% ABSTRACT (PAGE iii)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{ABSTRACT}}\\[0.5cm]
\end{center}

Large Language Models (LLMs) have achieved remarkable breakthroughs in natural language understanding, reasoning, and automated text synthesis. Despite these capabilities, their real-world adoption in mission-critical applications—including clinical decision support, legal analysis, scientific literature review, and academic education—is severely obstructed by AI hallucination. Hallucination occurs when an autoregressive language model generates plausible, grammatically coherent statements that deviate from ground truth, factual reality, or verifiable evidence. Traditional generative architectures rely exclusively on static parametric weights learned during pretraining, resulting in confident yet unsupported statements, factual contradictions, or completely fabricated entities and citations.

To address these fundamental vulnerabilities, this dissertation presents an \textbf{AI Hallucination Mitigation System} uniting multi-source hybrid retrieval, Reciprocal Rank Fusion (RRF), cross-encoder Natural Language Inference (NLI), token-level predictive uncertainty estimation, symbolic contradiction rules, and dynamic knowledge graph generation. The system extracts user queries through an interactive web interface and executes parallel sparse lexical search (BM25) and dense semantic vector search (FAISS IndexFlatIP with \texttt{all-MiniLM-L6-v2} embeddings) across trusted external knowledge repositories, including Wikipedia, Semantic Scholar, arXiv, and local scientific corpora. Retrieved passages are synthesized into structured context prompts via LangChain to ground generation strictly in verifiable evidence before inference.

Following generation, the system initiates an automated claim verification pipeline. Complex generated text is decomposed into discrete atomic propositions using dependency parse trees. Each claim is verified against retrieved evidence using a cross-encoder NLI model (\texttt{cross-encoder/nli-deberta-v3-small}) calibrated across three conservative stance classes: \texttt{SUPPORTED}, \texttt{REFUTED}, or \texttt{UNCERTAIN}. The pipeline integrates four distinct model-level signals: cross-encoder directional stance probabilities, dense cosine similarity, autoregressive token predictive uncertainty heuristics (GPT-2 negative log-likelihood), and symbolic contradiction filters targeting numerical, temporal, and polarity mismatches. The system also introduces a 12-pattern forensic diagnostics catalog to expose why and how errors manifest.

Empirical evaluation on the 5,183-paper SciFact benchmark and 300 development-set claims reveals that hybrid retrieval achieves a Recall@5 of 0.783 and Recall@10 of 0.850, improving Top-5 recall by +3.6\% over single-source dense retrieval. Component ablation confirms that cross-encoder NLI is the most vital module (Macro-F1 collapses from 0.355 to 0.180 without NLI), while uncertainty calibration prevents false binary confidence (+0.054 Macro-F1). The complete framework operates with an average verification latency of 0.458 seconds on standard hardware without requiring model retraining, establishing a robust, transparent baseline for trustworthy artificial intelligence.

\vspace{0.4cm}
\noindent \textbf{Keywords:} Artificial Intelligence, Large Language Models, AI Hallucination, Retrieval-Augmented Generation (RAG), Semantic Search, FAISS, Natural Language Inference, SciFact, Claim Verification, Uncertainty Calibration, Knowledge Graph.

\newpage

% ---------------------------------------------------------
% TABLE OF CONTENTS (PAGE iv)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{TABLE OF CONTENTS}}\\[0.4cm]
\end{center}

\begin{table}[H]
\centering
\small
\begin{tabularx}{\textwidth}{|c|X|c|}
\hline
\textbf{Chapter} & \textbf{Content} & \textbf{Page No.} \\
\hline
 & Declaration & i \\
\hline
 & Acknowledgement & ii \\
\hline
 & Abstract & iii \\
\hline
 & List of Figures & v \\
\hline
 & List of Tables & vi \\
\hline
\textbf{Chapter 1} & \textbf{Introduction} & \textbf{1--8} \\
\hline
1.1 & Overview and Background & 1 \\
1.2 & Large Language Models and Autoregressive Architecture & 2 \\
1.3 & The Phenomenon of AI Hallucination & 3 \\
1.4 & Causes of AI Hallucination & 4 \\
1.4.1 & Dependence on Learned Parametric Statistical Patterns & 4 \\
1.4.2 & Lack of Dynamic Context and Grounding Evidence & 4 \\
1.4.3 & Prompt Ambiguity and Underspecification & 4 \\
1.4.4 & Exposure Bias and Autoregressive Error Accumulation & 4 \\
1.4.5 & Decoding Strategy Vulnerabilities and Calibration Drift & 4 \\
1.5 & Retrieval-Augmented Generation (RAG) & 5 \\
1.6 & Semantic Similarity Search and Dense Vector Representations & 6 \\
1.7 & FAISS Vector Database and Indexing Principles & 7 \\
1.8 & Claim Verification, Motivation, and Basic Process & 8 \\
\hline
\textbf{Chapter 2} & \textbf{Literature Survey} & \textbf{9--16} \\
\hline
\textbf{Chapter 3} & \textbf{Problem Definition} & \textbf{17--22} \\
\hline
3.1 & Problem Statement and Industrial Context & 17 \\
3.2 & Formal Research Problem and Mathematical Formulation & 18 \\
3.2.1 & Study Hypotheses Formulation and Statistical Criteria & 19 \\
3.3 & Objectives of the Proposed Project & 20 \\
3.4 & Key Advantages and System Deliverables & 21 \\
3.5 & Scope and Boundary Conditions & 22 \\
\hline
\textbf{Chapter 4} & \textbf{Methodology (How the Project is Carried Out)} & \textbf{23--34} \\
\hline
4.1 & End-to-End System Architecture Overview & 23 \\
4.2 & Data Collection and Benchmark Preparation & 24 \\
4.3 & Multi-Source Hybrid Retrieval Engine & 25 \\
4.4 & Reciprocal Rank Fusion (RRF) and Score Normalization & 26 \\
4.5 & Context Construction and Grounded LLM Prompt Orchestration & 27 \\
4.6 & Atomic Claim Decomposition and Proposition Extraction & 28 \\
4.7 & Cross-Encoder Natural Language Inference Pipeline & 29 \\
4.8 & Token-Level Uncertainty Estimation and Entropy Heuristics & 30 \\
4.9 & Symbolic Contradiction Filtering & 31 \\
4.10 & Multi-Signal Stance Scoring Formulation and Calibration & 32 \\
4.11 & The 12 Hallucination Forensic Distortion Patterns & 33 \\
4.12 & Interactive Knowledge Graph Extraction and Dynamic Visualization & 34 \\
\hline
\textbf{Chapter 5} & \textbf{Requirements} & \textbf{35--40} \\
\hline
5.1 & Software Requirements Specification & 35 \\
5.2 & Hardware Requirements Specification & 36 \\
5.3 & Functional Requirements & 37 \\
5.4 & Non-Functional Requirements & 38 \\
5.5 & Interface Requirements & 39 \\
5.6 & Data Requirements and Database Schema Specifications & 40 \\
\hline
\textbf{Chapter 6} & \textbf{Implementation} & \textbf{41--48} \\
\hline
\textbf{Chapter 7} & \textbf{Results} & \textbf{49--56} \\
\hline
\textbf{Chapter 8} & \textbf{Conclusion and Future Scope} & \textbf{57--58} \\
\hline
 & \textbf{References} & \textbf{59--60} \\
\hline
\end{tabularx}
\end{table}

\newpage

% ---------------------------------------------------------
% LIST OF FIGURES (PAGE v)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{LIST OF FIGURES}}\\[0.4cm]
\end{center}

\begin{table}[H]
\centering
\small
\begin{tabularx}{\textwidth}{|c|X|c|}
\hline
\textbf{Figure No.} & \textbf{Caption} & \textbf{Page No.} \\
\hline
1.1 & Architecture of Large Language Model Autoregressive Generation & 2 \\
1.2 & Intrinsic vs. Extrinsic Hallucination Divergence Mechanics & 3 \\
1.3 & Retrieval-Augmented Generation Conceptual Framework & 5 \\
1.4 & High-Dimensional Semantic Embedding Vector Space and Cosine Proximity & 6 \\
\hline
2.1 & Taxonomy of Existing Hallucination Mitigation Methodologies in Literature & 9 \\
2.2 & Evolution of Information Retrieval in Language Models & 11 \\
2.3 & Cross-Encoder vs. Bi-Encoder Natural Language Inference Architectures & 13 \\
\hline
3.1 & Problem Context and Industrial Impact of Unmitigated AI Hallucination & 17 \\
3.2 & Formal Mathematical Model of Evidence-Grounded Claim Verification & 19 \\
3.3 & Overview of Proposed Multi-Stage Mitigation Objectives & 20 \\
\hline
4.1 & High-Level End-to-End System Workflow Diagram & 23 \\
4.2 & Decoupled Multi-Tier System Architecture Diagram & 24 \\
4.3 & Multi-Source Hybrid Retrieval and Reciprocal Rank Fusion Pipeline & 25 \\
4.4 & Multi-Signal Ensemble Hallucination Detection Framework & 28 \\
4.5 & Interactive Dynamic Knowledge Graph Extraction and Entity Mapping & 34 \\
\hline
5.1 & Three-Tier Software Deployment Architecture & 35 \\
5.2 & Hardware Resource Allocation and Model VRAM / RAM Footprint & 36 \\
5.3 & Use Case Diagram for User and Researcher Interacting with Mitigation Pipeline & 38 \\
\hline
6.1 & Data Ingestion, Text Chunking, and FAISS Vector Index Construction Pipeline & 42 \\
6.2 & Claim Decomposition, Cross-Encoder NLI Inference, and Decision Flow & 44 \\
6.3 & Dual-Mode Persistence Flowchart (MongoDB Atlas and In-Memory Fallback) & 46 \\
\hline
7.1 & Stance Classification Macro-F1 and Accuracy Across Baseline Configurations & 50 \\
7.2 & Evidence Retrieval Recall@1, Recall@5, and Recall@10 Comparison & 51 \\
7.3 & Component Removal Ablation Impact on Overall Macro-F1 Score & 52 \\
7.4 & Hallucination Risk Heatmap and Forensic Distortion Pattern Radar Analysis & 54 \\
\hline
\end{tabularx}
\end{table}

\newpage

% ---------------------------------------------------------
% LIST OF TABLES (PAGE vi)
% ---------------------------------------------------------
\begin{center}
{\Large \textbf{LIST OF TABLES}}\\[0.4cm]
\end{center}

\begin{table}[H]
\centering
\small
\begin{tabularx}{\textwidth}{|c|X|c|}
\hline
\textbf{Table No.} & \textbf{Title} & \textbf{Page No.} \\
\hline
2.1 & Chronological Review of Seminal Hallucination Mitigation Research & 10 \\
2.2 & Comparative Evaluation of Information Retrieval Backends for LLM Grounding & 12 \\
2.3 & Survey of Natural Language Inference and Fact-Checking Datasets & 14 \\
2.4 & Comparison of Token Uncertainty and Predictive Entropy Methods & 15 \\
2.5 & Summary of Multi-Agent Debate and Self-Correction Frameworks & 15 \\
2.6 & Domain-Specific Hallucination Constraints Across Industrial Use Cases & 16 \\
\hline
3.1 & Real-World Risks and Failure Modes in High-Stakes LLM Deployments & 18 \\
3.2 & Mathematical Notation and Formal Variable Definitions & 18 \\
3.3 & Definition of Formal Evaluation Hypotheses (H1, H2, H3) & 21 \\
3.4 & Statistical Testing Framework and Significance Thresholds & 21 \\
3.5 & Measurable Project Objectives and Performance Targets & 22 \\
3.6 & Comparison of Proposed Framework Deliverables vs. Conventional Solutions & 22 \\
3.7 & System Operational Boundaries and Assumptions & 22 \\
\hline
4.1 & Benchmark Dataset Specifications (SciFact and Reference Corpora) & 26 \\
4.2 & Embedding Models Evaluated for Dense Vector Retrieval & 26 \\
4.3 & Sparse vs. Dense vs. Hybrid Retrieval Hyperparameters & 29 \\
4.4 & Natural Language Inference Model Configuration and Class Label Mapping & 29 \\
4.5 & Symbolic Contradiction Filter Heuristic Rule Categories & 31 \\
4.6 & Multi-Signal Ensemble Fusion Weight Configuration & 31 \\
4.7 & Taxonomy and Operational Logic of the 12 Hallucination Forensic Distortion Patterns & 33 \\
\hline
5.1 & Software Platform and Programming Environment Specifications & 35 \\
5.2 & Minimum and Recommended Hardware Resource Requirements & 36 \\
5.3 & Functional Requirements Specification (FR-1 through FR-5) & 37 \\
5.4 & Functional Requirements Specification (FR-6 through FR-10) & 37 \\
5.5 & Non-Functional Requirements Specification (NFR-1 through NFR-6) & 38 \\
5.6 & RESTful API Endpoint Definitions and Payload Specifications & 39 \\
5.7 & Database Schema Entities, Attributes, and Data Types & 40 \\
\hline
6.1 & Production Technology Stack Components and Package Versions & 41 \\
\hline
7.1 & Baseline Configurations Evaluated in Experiments & 49 \\
7.2 & Hallucination Detection Performance Comparison (Precision, Recall, Macro-F1, Latency) & 50 \\
7.3 & Evidence Retrieval Performance Across Sparse, Dense, and Hybrid Modalities & 51 \\
7.4 & Systematic Component-Removal Ablation Study on SciFact Benchmark & 52 \\
\hline
\end{tabularx}
\end{table}

\newpage
"""
