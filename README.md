# COSC-650: Labs

Student starter notebooks for COSC-650: Applied LLM Systems at Maryville University. Open a notebook in Google Colab, run its setup cell and work through the assignment in Canvas. Local Jupyter and Python scripts may meet the same course requirements.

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

Each notebook installs its weekly dependencies. Weeks 1 and 2 use notebook libraries without the course adapter. Weeks 3 to 8 and the optional token notebook install the latest published [cosc-650-core](https://pypi.org/project/cosc-650-core/); their setup cells report its version and import location. No clone of the private course repository is needed.

Weeks 1 and 2 compute in the notebook runtime without Claude calls. From Week 3, model-dependent work uses Claude Code through your Claude Pro sign-in. In Colab, save the token created by `claude setup-token` as a Secret named `CLAUDE_CODE_OAUTH_TOKEN` and enable notebook access. If you can't run `claude setup-token` in a terminal on your own computer, the optional [token notebook](https://colab.research.google.com/github/craigtrim/COSC-650-LABS/blob/main/week-00/claude_pro_token.ipynb) creates the token in Colab.<!-- https://github.com/craigtrim/COSC-650-CORE/issues/3 --> Follow Claude Pro and Notebook Access in Canvas for the full setup. Local Jupyter uses your existing Claude Code sign-in.

The supplied adapter needs no paid API key. Missing access, fixture demonstrations and blocked calls remain labeled. A fixture result does not measure a live model. Another provider requires your own integration and access, with the same assignment evidence.

## Keep your work

The supplied examples show how the components fit together. The `TODO (you)` markers identify your assessed work; the Canvas assignment and rubric define the requirements.

Save your executed notebook and required supporting files to your own course repository on an assignment branch. In Colab, use **File > Save a copy in GitHub** and keep code cell output when saving. A notebook save does not preserve separate runtime files, such as generated datasets or result records. Save those before disconnecting and check the GitHub preview and branch contents.

Open one pull request, request a review from `craigtrim` and submit its URL in Canvas by the due date. Keep the PR open for review, address feedback and then merge it yourself. No separate PDF or HTML submission is required.

Each starter has an adjacent `.html` reader exported with Jupyter nbconvert. Download that file to read it locally. Interactive HTML replay demonstrations are separate teaching resources; the notebooks here execute your code.
