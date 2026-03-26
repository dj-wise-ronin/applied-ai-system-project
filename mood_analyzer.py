# mood_analyzer.py
"""
Rule based mood analyzer for short text snippets.

This class starts with very simple logic:
  - Preprocess the text
  - Look for positive and negative words
  - Compute a numeric score
  - Convert that score into a mood label
"""

from typing import List, Dict, Tuple, Optional

from dataset import POSITIVE_WORDS, NEGATIVE_WORDS


class MoodAnalyzer:
    """
    A very simple, rule based mood classifier.
    """

    def __init__(
        self,
        positive_words: Optional[List[str]] = None,
        negative_words: Optional[List[str]] = None,
    ) -> None:
        # Use the default lists from dataset.py if none are provided.
        positive_words = positive_words if positive_words is not None else POSITIVE_WORDS
        negative_words = negative_words if negative_words is not None else NEGATIVE_WORDS

        # Store as sets for faster lookup.
        self.positive_words = set(w.lower() for w in positive_words)
        self.negative_words = set(w.lower() for w in negative_words)

    # ---------------------------------------------------------------------
    # Preprocessing
    # ---------------------------------------------------------------------

    def preprocess(self, text: str) -> List[str]:
        """
        Convert raw text into a list of tokens the model can work with.
        """
        import re
        # Remove common punctuation symbols
        cleaned = re.sub(r"[.!?,;:]", "", text.strip().lower())
        tokens = cleaned.split()
        
        # Print tokens for verification as requested
        print(f"DEBUG: tokens -> {tokens}")
        
        return tokens

    # ---------------------------------------------------------------------
    # Scoring logic
    # ---------------------------------------------------------------------

    def score_text(self, text: str) -> int:
        """
        Compute a numeric "mood score" for the given text.
        
        Enhancements:
        - Basic negation handling (e.g., "not happy")
        - Word weighting (e.g., "love" vs "good")
        - Sarcasm detection: if positive words appear with negative context (e.g. "traffic")
        """
        tokens = self.preprocess(text)
        score = 0
        negations = {"not", "never", "no", "isnt", "wasnt", "arent", "neither", "nor"}
        
        # Define high-weight words
        high_weight = {"love", "hate", "amazing", "terrible", "awful", "great", "excellent"}
        
        # Check for situational negative context (Sarcasm detection)
        situational_negatives = {"stuck", "traffic", "broken", "lost", "waiting", "late", "boring"}
        has_negative_context = any(t in situational_negatives for t in tokens)
        
        negate_next = False
        for token in tokens:
            if token in negations:
                negate_next = True
                continue
            
            val = 0
            if token in self.positive_words:
                val = 2 if token in high_weight else 1
            elif token in self.negative_words:
                val = -2 if token in high_weight else -1
            
            if val != 0:
                if negate_next:
                    score -= val  # Flip sentiment for negation
                    negate_next = False
                elif has_negative_context and val > 0:
                    # Sarcasm fix: if we have a negative context, flip positive words
                    score -= val
                    print(f"DEBUG: Sarcasm detected on '{token}', flipping to negative.")
                else:
                    score += val
            elif negate_next:
                 negate_next = False

        return score

    # ---------------------------------------------------------------------
    # Label prediction
    # ---------------------------------------------------------------------

    def predict_label(self, text: str) -> str:
        """
        Turn the numeric score for a piece of text into a mood label.
        """
        # Note: We need to re-fetch tokens without re-processing everything for mixed check
        # But we'll re-run preprocess to keep it simple.
        tokens = self.preprocess(text)
        score = self.score_text(text)
        
        # Check for mixed sentiment: contains both positive and negative signals
        # and the score is relatively balanced (close to 0).
        has_pos = any(t in self.positive_words for t in tokens)
        has_neg = any(t in self.negative_words or t in {"stuck", "traffic", "broken"} for t in tokens)
        
        if has_pos and has_neg and -1 <= score <= 1:
            return "mixed"
            
        if score > 0:
            return "positive"
        elif score < 0:
            return "negative"
        else:
            return "neutral"

    # ---------------------------------------------------------------------
    # Explanations (optional but recommended)
    # ---------------------------------------------------------------------

    def explain(self, text: str) -> str:
        """
        Return a short string explaining WHY the model chose its label.

        TODO:
          - Look at the tokens and identify which ones counted as positive
            and which ones counted as negative.
          - Show the final score.
          - Return a short human readable explanation.

        Example explanation (your exact wording can be different):
          'Score = 2 (positive words: ["love", "great"]; negative words: [])'

        The current implementation is a placeholder so the code runs even
        before you implement it.
        """
        tokens = self.preprocess(text)

        positive_hits: List[str] = []
        negative_hits: List[str] = []
        score = 0

        for token in tokens:
            if token in self.positive_words:
                positive_hits.append(token)
                score += 1
            if token in self.negative_words:
                negative_hits.append(token)
                score -= 1

        return (
            f"Score = {score} "
            f"(positive: {positive_hits or '[]'}, "
            f"negative: {negative_hits or '[]'})"
        )
