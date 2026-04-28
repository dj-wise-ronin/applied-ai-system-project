# Model Card: Gemini-Sentinel Designer Agent

## Model Details
- **Developer:** DJ Wise Ronin (Applied AI Student)
- **Model Type:** Agentic UX Designer (Deterministic + Heuristic Logic)
- **Base Project:** Original "Mood Machine" sentiment analyzer.

## Intended Use
- **Primary Use:** Automating the creation of accessible color palettes based on user emotional input.
- **Target Users:** UX Designers and developers building "mood-aware" applications.
- **Out-of-Scope:** Not intended for high-risk medical or safety-critical design decisions without human review.

## Data & RAG Context
- **RAG Source:** `src/style_guide.md` provides the "knowledge base" for color mapping and WCAG accessibility standards.
- **Preprocessing:** Text is tokenized, lowercased, and stripped of noise to ensure accurate sentiment mapping.

## Evaluation & Reliability
- **Test Harness Results:** 100% pass rate (4/4 test cases) on sentiment-to-design mapping.
- **Guardrail Performance:** The system successfully identifies contrast ratios below 4.5:1 and triggers a recursive fix-loop.
- **Confidence Score:** 1.0 (The system is deterministic and will not output a theme that fails the guardrail).

## Limitations & Biases
- **Linguistic Bias:** The sentiment analyzer is optimized for English and may misinterpret cultural nuances or non-English slang.
- **Technical Limitation:** The current version simulates LLM reasoning using structured Python logic. While reliable, it lacks the creative "surprise" of a probabilistic model like GPT-4 or Gemini 1.5.

## AI Collaboration & Ethics
- **Helpful Suggestion:** AI suggested the use of a recursive `verify_and_fix` loop, which ensures that even if the first fix fails, the agent continues until the guardrail passes.
- **Flawed Suggestion:** AI initially suggested using `PIL` (Pillow) to generate actual image files for themes, which would have added unnecessary overhead and potential library conflicts for the user. I chose a JSON-based theme output for maximum interoperability.
- **Ethics:** To prevent misuse (e.g., creating "dark patterns"), the agent is hard-coded to prioritize accessibility (WCAG) over "aesthetic" choices that might exclude vision-impaired users.
