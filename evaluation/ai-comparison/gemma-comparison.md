# Gemma 4 12B Instruct comparison

On 8 December 2026, Gemma answered the same five curriculum evidence questions under all three previously recorded conditions. Each question carried three marks. All 15 calls completed with a normal stop. Two AI assessors separately applied the frozen rubric and agreed on all 45 binary marks. [Gemma answers](gemma-observed.jsonl) · [Marks and reasons](gemma-marks.json) · [Model identity, settings and file hashes](gemma-receipt.json)

| Evidence and prompts | Earlier model | Earlier score | Gemma score | Gemma answers earning all three marks |
| --- | --- | ---: | ---: | ---: |
| Original evidence cards | Qwen2.5 1.5B | 6/15 | **12/15** | 2/5 |
| Same cards with the previously revised prompts | Qwen2.5 1.5B | 9/15 | **12/15** | 3/5 |
| Original questions with typed evidence fields | Qwen3 4B | 14/15 | **14/15** | 4/5 |

| Gemma result by question | Original | Revised | Typed |
| --- | ---: | ---: | ---: |
| OECD draft and final editions | 3/3 | 2/3 | 3/3 |
| KS1 understanding and illustrative example | 3/3 | 3/3 | 3/3 |
| Art and design, editorial inference and subject-wide absence | 2/3 | 1/3 | 2/3 |
| School mathematics and undergraduate physics studies | 2/3 | 3/3 | 3/3 |
| Independent proposal and DfE status | 2/3 | 3/3 | 3/3 |

The typed scores conceal a difference that matters to a teacher. Gemma identified the AI art activity as an editorial suggestion and correctly limited the absence claim. It omitted the draft requirement for pupils to make their own creative work and share ideas. Qwen3 recovered the creative-work wording but omitted the editorial attribution. [Typed question and source fields](typed-cases.json) · [Qwen3 answers](typed-observed.jsonl)

Revising the prompts helped Gemma distinguish the school and undergraduate evidence and identify the independent proposal’s status. It lost marks elsewhere. On OECD editions it put 19 on the correct final-publication line, then concluded “Number 2 belongs to the final publication”. Both assessors withheld the mark for an unambiguous final count. The revised art prompt asked about the suggested activity and absence but did not expressly ask for the curriculum wording that still earned a mark. [Prompts](cases.json) · [Per-criterion decisions](gemma-marks.json)

The card trials used the original Ollama prompts and inference options. The typed trial reused Qwen3’s exact system and user messages, temperature, seed and output limit through Ollama’s chat endpoint. Qwen3 used a standalone llama.cpp server. These are five repeated, supplied-evidence questions scored by AI assessors. They measure performance on this material. Human judgement and performance on unseen questions remain unmeasured.

### Replay the Gemma trial

The local run used Ollama 0.40.21, the Q4_K_M distribution of Google DeepMind’s instruction-tuned 12B checkpoint, temperature zero, seed 42 and thinking disabled. The target model ran on CPU with the bundled speculative drafter on Metal. The client checks the complete registry manifest digest before sending any questions. [Google model card](https://huggingface.co/google/gemma-4-12B-it) · [Ollama distribution](https://ollama.com/library/gemma4:12b-it-q4_K_M) · [Replay client](gemma_client.py)

With a local Ollama server running, use the following commands from the repository root. The client writes one JSON line per completed call. Use `--arm typed` or `--case inference` to select part of the trial. The offline check verifies all recorded answers and their marks without loading a model.

```sh
ollama pull gemma4:12b-it-q4_K_M
python3 -B evaluation/ai-comparison/gemma_client.py --port 11434
python3 -B evaluation/ai-comparison/check.py
```
