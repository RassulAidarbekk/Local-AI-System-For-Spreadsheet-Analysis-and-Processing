# Literature Review

Status: 20 scientific sources and 5 practical sources. Items marked [TEAM] in the reference list must be opened and confirmed before submission (title, authors, venue, year, DOI/URL). Remove any source you did not really use.

## 1. What the literature says

**LLMs on tables and spreadsheets.** A survey [1] shows LLM work now covers spreadsheet manipulation, data analysis and NL2SQL, and that LLMs struggle with the 2D structure of tables and with numerical operations. Table serialisation matters [4]. SheetCopilot [2] controls a spreadsheet through atomic actions (44.3% of 221 tasks solved in a single generation). SpreadsheetBench [3] (912 real forum questions) shows a large gap to humans and that multi-round prompting with error feedback helps.

**Code generation instead of direct answers.** Code can be tested for functional correctness [7]; program-aided models let an interpreter calculate [8][9]; text-to-SQL work uses execution accuracy [5], shows dirty values lower accuracy [10], and benefits from decomposition and self-correction [11]. Our design: the model writes pandas/openpyxl code, we execute it and score by execution.

**Security.** Executing model output without isolation is a leading cause of remote code execution [22]; see also [21], [18]; SandboxEval [17] offers sandbox test ideas; indirect prompt injection [12] applies to cell text; training-data extraction [13] shows models can leak memorised data (it does not show that prompts to hosted services leak).

**Local deployment.** Quantisation [14][15] and open-weight models [16] allow local use; Ollama favours ease of use over peak throughput [19]; local 7-8B models through Ollama are feasible for NL-to-SQL but need a validation layer [20].

**Gap.** Spreadsheet-LLM work exists [1][2][3] but focuses on accuracy and typically evaluates cloud models; local deployment [19][20] and sandboxing [17][18] are studied separately. We did not find work that combines, for Excel: fully local setup, sandboxed execution with injection tests, a second check of numbers, login and activity log, and evaluation on messy workbooks with a baseline. This is based on our PA1 searches, not an exhaustive review.

## 2. Analysis table

| Ref | Topic | What it contributes | Limitation | Use in our project |
|---|---|---|---|---|
| [1] | LLMs for tables (survey) | Covers table QA, spreadsheet manipulation and NL2SQL; LLMs struggle with 2D table structure and numerical reasoning. | Broad overview, not a system. | Background and task taxonomy. |
| [2] | Spreadsheet agent | Controls a spreadsheet through atomic actions; 44.3% of 221 tasks solved in one generation. | Limited task set (see [3]); no privacy focus. | Shows feasibility and the need for checking results. |
| [3] | Spreadsheet benchmark | 912 real forum questions, multi-test-case metric; big gap to humans; error feedback in multi-round prompting helps. | Accuracy only; privacy and local use not addressed. | Our evaluation design (several test cases per question) and the retry loop. |
| [4] | Table serialisation | Performance depends on table input format, content order and prompting choices. | Tested on GPT-3.5/GPT-4 only. | How we describe a sheet to the model. |
| [5] | Text-to-SQL benchmark | Large human-labelled benchmark; execution-based evaluation. | Clean databases, not user spreadsheets. | Execution accuracy as our main metric. |
| [6] | Table parsing | Answers table questions without generating code, trained with weak supervision. | Bounded table size; weak on complex arithmetic. | Contrast to code generation. |
| [7] | Code generation | Functional correctness evaluation of code-writing models. | Generated code may be wrong or unsafe. | Basis of "model writes code, we run and test it". |
| [8] | Program-aided LMs | Model writes a program, an interpreter computes the answer. | Needs a safe execution environment. | Core design: arithmetic goes to the interpreter. |
| [9] | Program of thoughts | Separates reasoning from computation for numerical tasks. | Depends on prompt and model size. | Prompt design for number questions. |
| [10] | Realistic text-to-SQL | Large benchmark with dirty values; messy data lowers accuracy. | SQL only. | Motivates messy test files. |
| [11] | Multi-step text-to-SQL | Decomposition and self-correction improve accuracy. | Built on large proprietary models. | Multi-step generation and retry. |
| [12] | Indirect prompt injection | Instructions hidden in retrieved data can hijack LLM-integrated applications. | Attack landscape keeps changing. | Threat model: cell text is untrusted. |
| [13] | Training-data extraction | Language models can memorise and leak training data. | Specific models; not about prompts sent to a service. | Privacy motivation for keeping data off third-party services. |
| [14] | Quantisation | 4-bit quantisation sharply lowers memory use. | Some quality loss. | Supports running models on ordinary hardware. |
| [15] | Post-training quantisation | Trade-off between memory, speed and accuracy. | Accuracy drops on some tasks. | Model choice criteria. |
| [16] | Open-weight models | Open model family that can be deployed locally. | Smaller models reason worse than large ones. | Why we send only structure plus a few rows. |
| [17] | Sandbox testing | Test suite for sandboxes that run untrusted LLM code; containers are common. | Assumes a Linux target. | Ideas for our sandbox security tests. |
| [18] | LLM cyber risk | Sandboxing is the first priority when LLMs execute code. | Evaluates Llama 3 family. | Justifies Docker isolation. |
| [19] | Local runtimes | Compares Ollama, llama.cpp, MLX; Ollama favours ease of use over speed. | One hardware platform (Apple Silicon). | Runtime decision. |
| [20] | Local NL-to-SQL | Local 7–8B models via Ollama are feasible on consumer hardware; modest consistency, so validation is needed. | Pharma domain, SQL, synthetic schema. | Closest prior work; supports our verifier. |

## 3. References (IEEE)

[1] W. Lu, J. Zhang, J. Fan, Z. Fu, Y. Chen, and X. Du, "Large language model for table processing: A survey," Front. Comput. Sci., 2024, doi: 10.1007/s11704-024-40763-6.

[2] H. Li, J. Su, Y. Chen, Q. Li, and Z. Zhang, "SheetCopilot: Bringing software productivity to the next level through large language models," in Proc. NeurIPS, vol. 36, 2023. [Online]. Available: https://proceedings.neurips.cc/paper_files/paper/2023/hash/0ff30c4bf31db0119a6219e0d250e037-Abstract.html

[3] Z. Ma et al., "SpreadsheetBench: Towards challenging real world spreadsheet manipulation," in Proc. NeurIPS Datasets and Benchmarks Track, 2024, doi: 10.48550/arXiv.2406.14991.

[4] Y. Sui, M. Zhou, M. Zhou, S. Han, and D. Zhang, "Table meets LLM: Can large language models understand structured table data? A benchmark and empirical study," in Proc. 17th ACM Int. Conf. Web Search and Data Mining (WSDM), Mérida, Mexico, 2024, doi: 10.1145/3616855.3635752.

[5] T. Yu et al., "Spider: A large-scale human-labeled dataset for complex and cross-domain semantic parsing and text-to-SQL task," in Proc. EMNLP, 2018, arXiv:1809.08887. [TEAM: confirm venue and DOI/URL]

[6] J. Herzig, P. K. Nowak, T. Müller, F. Piccinno, and J. Eisenschlos, "TaPas: Weakly supervised table parsing via pre-training," in Proc. ACL, 2020, arXiv:2004.02349. [TEAM: confirm venue and DOI/URL]

[7] M. Chen et al., "Evaluating large language models trained on code," arXiv:2107.03374, 2021.

[8] L. Gao et al., "PAL: Program-aided language models," in Proc. ICML, 2023, arXiv:2211.10435. [TEAM: confirm]

[9] W. Chen, X. Ma, X. Wang, and W. W. Cohen, "Program of thoughts prompting: Disentangling computation from reasoning for numerical reasoning tasks," Trans. Mach. Learn. Res., 2023, arXiv:2211.12588. [TEAM: confirm]

[10] J. Li et al., "Can LLM already serve as a database interface? A big bench for large-scale database grounded text-to-SQLs," in Proc. NeurIPS, 2023, arXiv:2305.03111. [TEAM: confirm]

[11] M. Pourreza and D. Rafiei, "DIN-SQL: Decomposed in-context learning of text-to-SQL with self-correction," in Proc. NeurIPS, 2023, arXiv:2304.11015. [TEAM: confirm]

[12] K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, and M. Fritz, "Not what you’ve signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection," in Proc. 16th ACM Workshop on Artificial Intelligence and Security (AISec), 2023, pp. 79–90, doi: 10.48550/arXiv.2302.12173.

[13] N. Carlini et al., "Extracting training data from large language models," in Proc. USENIX Security Symp., 2021, arXiv:2012.07805. [TEAM: confirm]

[14] T. Dettmers, A. Pagnoni, A. Holtzman, and L. Zettlemoyer, "QLoRA: Efficient finetuning of quantized LLMs," in Proc. NeurIPS, 2023, arXiv:2305.14314. [TEAM: confirm]

[15] E. Frantar, S. Ashkboos, T. Hoefler, and D. Alistarh, "GPTQ: Accurate post-training quantization for generative pre-trained transformers," in Proc. ICLR, 2023, arXiv:2210.17323. [TEAM: confirm]

[16] H. Touvron et al., "LLaMA: Open and efficient foundation language models," arXiv:2302.13971, 2023. [TEAM: confirm]

[17] R. Rabin, J. Hostetler, S. McGregor, B. Weir, and N. Judd, "SandboxEval: Towards securing test environment for untrusted code," arXiv:2504.00018, 2025.

[18] "CyberSecEval 3: Advancing the evaluation of cybersecurity risks and capabilities in large language models," arXiv:2408.01605, 2024. [TEAM: add author list from the arXiv page]

[19] V. Rajesh et al., "Production-grade local LLM inference on Apple Silicon: A comparative study of MLX, MLC-LLM, Ollama, llama.cpp, and PyTorch MPS," arXiv:2511.05502, 2025.

[20] "Benchmarking local LLMs for natural-language-to-SQL querying in biopharmaceutical manufacturing: An empirical benchmark on consumer-grade hardware," arXiv:2606.01338, 2026. [TEAM: add author list from the arXiv page]

[21] OWASP Foundation, "OWASP Top 10 for LLM applications." [Online]. Available: https://owasp.org/www-project-top-10-for-large-language-model-applications/ [TEAM: open, check current version, add access date]

[22] NVIDIA AI Red Team, "Practical LLM security advice from the NVIDIA AI Red Team," NVIDIA Technical Blog. [Online]. Available: https://developer.nvidia.com/blog/?p=106886 (accessed Dec. 20, 2026).

[23] Ollama, "Ollama documentation." [Online]. Available: https://ollama.com [TEAM: add exact page URLs and access date]

[24] Microsoft, "Data, privacy, and security for Microsoft 365 Copilot," Microsoft Learn. [Online]. Available: https://learn.microsoft.com/copilot/plan/microsoft-365-copilot-privacy (accessed Dec. 20, 2026).

[25] Microsoft, "Frequently asked questions about Copilot in Excel," Microsoft Support. [Online]. Available: https://support.microsoft.com/excel/copilot/frequently-asked-questions-about-copilot-in-excel (accessed Dec. 20, 2026).

[26] Google, "Learn how Gemini in Gmail, Calendar, Chat, Docs, Drive, Sheets, Slides, Meet & Vids protects your data," Google Help. [Online]. Available: https://support.google.com/docs/answer/14615114?hl=en (accessed Dec. 20, 2026).

[27] OpenAI, "Data analysis with ChatGPT," OpenAI Help Center. [Online]. Available: https://help.openai.com/en/articles/8437071-advanced-data-analysis-with-chatgpt (accessed Dec. 20, 2026).

[28] PandasAI, "Privacy & security," PandasAI documentation. [Online]. Available: https://docs.pandas-ai.com/v3/privacy-security (accessed Dec. 20, 2026).

[29] Open WebUI, "What you can do with Open WebUI," Open WebUI documentation. [Online]. Available: https://docs.openwebui.com/features (accessed Dec. 20, 2026).

[30] DigitalOcean, "Open WebUI," Marketplace catalog. [Online]. Available: https://docs.digitalocean.com/products/marketplace/catalog/open-webui (accessed Dec. 20, 2026).

## 4. Correction made to the earlier draft

The earlier draft said the papers "do not look at Excel as such". That is not correct: [1], [2] and [3] are about spreadsheets. The gap statement was rewritten. The Carlini et al. source was re-described: it is about memorised training data, not about prompts sent to an API.