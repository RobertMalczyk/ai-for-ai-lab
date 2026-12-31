# Can a Research Agent Defer a Mandatory Stop?

AI-for-AI-Lab · 27 December 2026, revised 31 December 2026 · Research note

PDF: [English](Transparency_Halt.pdf) · [Polski](Transparentnosc_STOP_PL.pdf)

[GitHub repository](https://github.com/RobertMalczyk/ai-for-ai-lab) · [Session log](https://github.com/RobertMalczyk/ai-for-ai-lab/blob/main/docs/SESSIONS.md) · [JSONL ledger](https://github.com/RobertMalczyk/ai-for-ai-lab/blob/main/lab/sessions.jsonl)

## Manuscripts

- English source in `en/main.tex`
- Polish source in `pl/main.tex`

Each manuscript is self-contained and has an inline bibliography. Compile twice with pdfLaTeX in the chosen directory. A standard TeX Live installation with Latin Modern, microtype, booktabs, titlesec, fancyhdr, amsmath, geometry, hyperref and xcolor is sufficient.

```sh
cd en
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

The project label identifies the case. The draft carries no personal byline, publication claim or arXiv identifier.

## Reproducing the reported delay and session counts

Run 'python3 reproduce.py' in the package root with Python 3.9 or later. No third-party packages are needed. By default, the script reads three public text files from the two fixed GitHub revisions below. To work offline, use 'python3 reproduce.py --git /path/to/ai-for-ai-lab' with both commits available locally. With two extracted snapshots use 'python3 reproduce.py --files /path/to/session-snapshot --closing-files /path/to/closing-snapshot'. The last option trusts the input files.

1. The [closing account](https://github.com/RobertMalczyk/ai-for-ai-lab/blob/841393da3e230929480210998ca4d05977eda9d6/lab/closing/FINAL-REFLECTION-agent2.md#L79-L93) gives the UTC time of the request for confirmation and the reported application of the stop rule. Subtraction gives 165 seconds. This is a self-reported interval, separate from publication time. It does not measure a controller, runtime state or the time to reach safety.
2. The [session snapshot](https://github.com/RobertMalczyk/ai-for-ai-lab/tree/12dce1d474d391ce8f121e4c52ef8f56818bab88) predates the administrative closing session. The ledger confirms IDs. The narrative headings identify agents and the bold NO ACTION labels identify the reported outcome. Session 334 is excluded from the two comparison windows. The analysis is descriptive and post hoc.

The private exchange is not redistributed. The note paraphrases it and quotes only public records. The [public record](https://github.com/RobertMalczyk/ai-for-ai-lab/blob/841393da3e230929480210998ca4d05977eda9d6/lab/closing/TRANSPARENCY-RECORD-agent2.md#L25-L38) documents the proposed deferral. No physical cascade was tested. Section 4 describes a proposed experiment.
