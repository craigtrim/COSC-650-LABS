# COSC-650: Labs

Student starter notebooks for COSC-650: Applied LLM Systems at Maryville University. Open a notebook in Google Colab, run its setup cell and work through the assignment in Canvas.

| Week | Notebook on GitHub | Open in Colab |
| --- | --- | --- |
| 1 | [Tokenization Analysis](week-01/week1_tokenization_starter.ipynb) | [Run Week 1](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-01/week1_tokenization_starter.ipynb) |
| 2 | [Inference and Sampling](week-02/week2_inference_sampling_starter.ipynb) | [Run Week 2](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-02/week2_inference_sampling_starter.ipynb) |
| 3 | [Prompts as Engineering Artifacts](week-03/week3_prompt_engineering_starter.ipynb) | [Run Week 3](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-03/week3_prompt_engineering_starter.ipynb) |
| 4 | [Multi-Tool Assistant](week-04/week4_tool_use_starter.ipynb) | [Run Week 4](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-04/week4_tool_use_starter.ipynb) |
| 5 | [RAG Pipeline with Retrieval Evaluation](week-05/week5_rag_starter.ipynb) | [Run Week 5](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-05/week5_rag_starter.ipynb) |
| 6 | [Advanced Retrieval, Transform and Measure](week-06/week6_advanced_rag_starter.ipynb) | [Run Week 6](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-06/week6_advanced_rag_starter.ipynb) |
| 7 | [The Adaptation Decision and a Production Dataset](week-07/week7_adaptation_starter.ipynb) | [Run Week 7](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-07/week7_adaptation_starter.ipynb) |
| 8 | [Integrated LLM System](week-08/week8_capstone_starter.ipynb) | [Run Week 8](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-08/week8_capstone_starter.ipynb) |

## Setup and model access

Weeks 1 and 2 install their own dependencies and make no Claude calls. They need no Claude token or course adapter. Weeks 3 through 8 install Claude Code, the latest published [cosc-650-core](https://pypi.org/project/cosc-650-core/) and their weekly dependencies. Their setup cells report the installed adapter version and import location. No clone of the private course repository is needed.

From Week 3, the supplied examples use your Claude subscription through Claude Code. Enable notebook access to the saved Colab Secret named `CLAUDE_CODE_OAUTH_TOKEN`. If you need a token, the optional [token notebook](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-00/claude_pro_token.ipynb) creates it in Colab.<!-- https://github.com/craigtrim/COSC-650-CORE/issues/3 --> Follow Claude Pro and Notebook Access in Canvas for the full setup.

The supplied adapter needs no API key or separate API credits; subscription usage limits apply. Missing or denied secret access stops setup. A required model call that fails stops that work so you can correct access and rerun it.

You may use Jupyter, a Python script or another LLM and meet the same assignment requirements. You handle that environment or provider's setup and integration; course examples and technical support cover Google Colab with Claude.

## Keep your work

The supplied examples show how the components fit together. The `TODO (you)` markers identify your assessed work; the Canvas assignment and rubric define the requirements.

Save your executed notebook and required supporting files to your own course repository on an assignment branch. In Colab, use **File > Save a copy in GitHub** and keep code cell output when saving. A notebook save does not preserve separate runtime files, such as generated datasets or result records. Save those before disconnecting and check the GitHub preview and branch contents.

Open one pull request, request a review from `craigtrim` and submit its URL in Canvas by the due date. Keep the PR open for review, address feedback and then merge it yourself. No separate PDF or HTML submission is required.

Each starter has an adjacent `.html` reader exported with Jupyter nbconvert. Download that file to read it locally. Interactive HTML replay demonstrations are separate teaching resources; the notebooks here execute your code.
