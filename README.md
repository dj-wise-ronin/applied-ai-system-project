# Gemini-Sentinel: Autonomous Purple Team Investigator (Final Project)

## Project Overview
This project extends the original **Mood Machine** (Module 3 Lab). 
While the original project was a simple rule-based mood classifier, this enhanced system—**Gemini-Sentinel**—is an **Autonomous UX Design Agent** that uses Agentic Workflows and RAG to create accessible design systems based on human emotion.

### Original Scope vs. New AI Features
- **Original Scope:** Rule-based token scoring for mood classification (Positive/Negative).
- **Substantial New Features:**
    - **Agentic Workflow:** Implements a Multi-step "Plan -> Verify -> Fix" loop for design generation.
    - **RAG Enhancement:** Custom indexing of `style_guide.md` to inform the agent's design choices.
    - **Reliability Guardrail:** A functional Contrast Validator that ensures WCAG AA compliance.
    - **Self-Critique:** The agent detects accessibility failures and iteratively fixes its own output.

---

## System Architecture
The system follows an Agentic RAG architecture:

![System Architecture](assets/architecture.png)

1. **Input:** User provides a natural language description of their mood/requirements.
2. **Retrieval (RAG):** The system queries the `style_guide.md` for emotional color mapping and accessibility rules.
3. **Agentic Planning:** The Designer Agent proposes a design (Colors, Patterns, Logic).
4. **Reliability Guardrail:** The `ContrastGuardrail` validates the proposed colors.
5. **Self-Correction Loop:** If validation fails, the agent critiques the output and regenerates a fixed version.
6. **Output:** A verified, accessible JSON design theme.

*(See architecture diagram in `/assets/architecture.mermaid`)*

---

## Installation and Setup

1. **Clone the repo:**
   ```bash
   git clone <repo-url>
   cd applied-ai-system-final
   ```

2. **Setup Environment:**
   No external dependencies are required for the core logic (Pure Python).
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Run the Demonstration:**
   ```bash
   python src/designer_agent.py
   ```

4. **Run the Test Harness (Evaluation):**
   ```bash
   python tests/test_harness.py
   ```

---

## Demonstration Walkthrough

### 1. Handling "Breaker" Inputs (Self-Correction Loop)
When a user provides a "Negative" sentiment, the agent initially plans a professional dark theme. However, it intentionally picks a text color that is too dim. The **Contrast Guardrail** catches this, and the Agent self-corrects.

**Input:** `"I am feeling a bit blue and sad today."`

**Output:**
```text
[Agent] Analysis: User feels 'negative'. Planning design...
[Agent] Verifying accessibility...
[Guardrail] FAIL: Contrast ratio 1.71 is below 4.5
[Agent] Self-Critique: The text color is too similar to the background. Adjusting for readability...
[Agent] Verifying accessibility...
[Guardrail] PASS: Accessibility standards met.
--- WORKFLOW COMPLETE ---
{
  "thought": "Detected negative mood... (Auto-corrected for WCAG contrast compliance)",
  "colors": {
    "background": "#111827",
    "text": "#FFFFFF",
    "accent": "#312E81"
  },
  "pattern": "Muted/Professional"
}
```

### 2. Automated Test Harness (Reliability)
We run a dedicated evaluation script to ensure the system behaves consistently across all mood types.

**Execution:** `python3 tests/test_harness.py`

**Results:**
```text
========================================
SUMMARY: 4/4 Tests Passed
Confidence Score: 100.0%
========================================
```

---

## Loom Video Walkthrough
[Click here to watch the end-to-end system demonstration](INSERT_YOUR_LINK_HERE)

---

## Reflection on AI Collaboration

### AI Usage
During development, I used AI to:
1. **Design the Architecture:** Collaborated with Gemini to transition from a classifier to an agentic system.
2. **Debug Color Logic:** Used AI to verify the WCAG luminance formulas.

### Helpful vs. Flawed Suggestions
- **Helpful:** The suggestion to use a recursive `verify_and_fix` loop made the agent's "Self-Correction" behavior very robust.
- **Flawed:** An early suggestion to use `opencv` for color analysis was overly complex; switching to a simple math-based `reliability.py` was more efficient and reliable.

### Future Improvements
- **Real LLM Integration:** Currently uses a simulated reasoning engine; a real API connection would allow for infinitely creative themes.
- **Image Generation:** Integrate DALL-E or Midjourney to generate background textures based on the mood.
