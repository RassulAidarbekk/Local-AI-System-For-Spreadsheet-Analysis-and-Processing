# Existing Systems Comparison

Every statement has a source number from the list below. "Not stated" means the source opened does not say it. Sources accessed 20 December 2026. Features change quickly: test free tiers or trials where you can.

| Criterion | S1 ChatGPT data analysis | S2 Copilot in Excel | S3 Gemini in Sheets | S4 PandasAI | S5 Ollama + Open WebUI | Ours (target) |
|---|---|---|---|---|---|---|
| C1 Fully offline / on-premise | No: cloud service [27] | No: runs in the Microsoft cloud; cannot be turned off separately from Copilot Chat [25][24] | No: Google Workspace cloud [26] | Library runs locally; the LLM is configurable, the examples use a cloud LLM; local model not shown in sources checked [28] | Yes: designed to run entirely offline, supports Ollama [30] | Yes |
| C2 Data stays in the organisation | No: files are uploaded; storage and retention rules apply [27] | Stays in Microsoft’s service boundary with enterprise data protection; stored per contract; processing may happen in the US, EU or other regions [24] | Not used to train Gemini; prompts and outputs not stored without permission; still processed by Google [26] | Depends on the chosen LLM [28] | Yes, when self-hosted [29][30] | Yes |
| C3 Real xlsx files (sheets, formulas, messy layout) | Partly: reads .xls/.xlsx/.csv, but advises one table per sheet and clean headers [27] | Yes: edits workbooks directly [25] | In Google Sheets; xlsx handling not stated in source [26] | CSV shown in sources; xlsx not shown [28] | Partly: file upload and RAG; no spreadsheet-specific handling stated [29] | Yes (own Excel module) |
| C4 Natural-language analysis | Yes [27] | Yes [25] | Yes [26] | Yes [28] | Yes (chat) [29] | Yes |
| C5 Excel formula generation | Not stated in source checked [27] | Not stated as a named feature; lists generating and transforming data [25] | Not stated in source checked [26] | Not stated [28] | Not stated [29] | Yes (FR7) |
| C6 Shows and checks how the result was calculated | Shows code (View Analysis); source tells the user to review code and results [27] | Plan mode shows a plan before editing; no independent numeric check stated [25] | Not stated [26] | Generates and runs Python; Docker sandbox recommended [28] | Code execution with optional isolation; no numeric check stated [29] | Yes: code shown plus second check (FR6, FR8) |
| C7 Access control | Account/workspace settings [27] | Organisation admin controls [25][24] | Workspace-level; details not in source [26] | Not in open-source docs; enterprise tier mentions custom security policies [28] | Yes: roles, groups, per-resource permissions, SSO/LDAP [29] | Yes: token login, per-user files (FR11) |
| C8 Activity log | Not stated [27] | Org-level auditing and retention referenced [24] | Not stated [26] | Enterprise tier mentions monitoring [28] | Traces via OpenTelemetry listed; a per-query log is not stated [29] | Yes: user, time, file, question, code, outcome (FR12) |
| C9 Cost | Plan-dependent [27] | Licence-based; price not checked | Plan-based; price not checked [26] | Open source (MIT) plus paid enterprise [28] | Self-hosted; licence terms not checked; needs hardware | Free software plus hardware |
| C10 Setup effort | None | Low | Low | Medium (Python, Docker) | Medium | Medium |

## Conclusion

Cloud tools are convenient but process the file at a third party, even with enterprise protections [24][26][27]. Open WebUI with Ollama already has roles, groups and SSO [29], so access control and chat are not our differentiator; PandasAI documents a Docker sandbox [28]. Our gap is the integrated, Excel-specific whole: messy-workbook handling, no-network sandbox, second check of numbers, per-query log, and measured prompt-injection resistance.

## Sources

[24] Microsoft, "Data, privacy, and security for Microsoft 365 Copilot," Microsoft Learn. [Online]. Available: https://learn.microsoft.com/copilot/plan/microsoft-365-copilot-privacy (accessed Dec. 20, 2026).

[25] Microsoft, "Frequently asked questions about Copilot in Excel," Microsoft Support. [Online]. Available: https://support.microsoft.com/excel/copilot/frequently-asked-questions-about-copilot-in-excel (accessed Dec. 20, 2026).

[26] Google, "Learn how Gemini in Gmail, Calendar, Chat, Docs, Drive, Sheets, Slides, Meet & Vids protects your data," Google Help. [Online]. Available: https://support.google.com/docs/answer/14615114?hl=en (accessed Dec. 20, 2026).

[27] OpenAI, "Data analysis with ChatGPT," OpenAI Help Center. [Online]. Available: https://help.openai.com/en/articles/8437071-advanced-data-analysis-with-chatgpt (accessed Dec. 20, 2026).

[28] PandasAI, "Privacy & security," PandasAI documentation. [Online]. Available: https://docs.pandas-ai.com/v3/privacy-security (accessed Dec. 20, 2026).

[29] Open WebUI, "What you can do with Open WebUI," Open WebUI documentation. [Online]. Available: https://docs.openwebui.com/features (accessed Dec. 20, 2026).

[30] DigitalOcean, "Open WebUI," Marketplace catalog. [Online]. Available: https://docs.digitalocean.com/products/marketplace/catalog/open-webui (accessed Dec. 20, 2026).