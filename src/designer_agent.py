import sys
import os
import json
# Import your original project classes
from mood_analyzer import MoodAnalyzer
from reliability import ContrastGuardrail

class SentientDesigner:
    def __init__(self, style_guide_path):
        with open(style_guide_path, 'r') as f:
            self.style_guide = f.read()
        self.mood_machine = MoodAnalyzer()

    def get_context(self, mood_label, original_text):
        return f"User Text: '{original_text}'\nDetected Mood: {mood_label}\n\nStyle Guide Reference:\n{self.style_guide}"

    def plan_design(self, mood_label, original_text):
        print(f"[Agent] Analysis: User feels '{mood_label}'. Planning design...")
        
        # Mapping Mood to Styles (simulating RAG/Reasoning logic)
        if mood_label == "positive":
            colors = {"background": "#FFFFFF", "text": "#333333", "accent": "#FACC15"}
            pattern = "Vibrant/Modern"
        elif mood_label == "negative":
            # Intentional 'mistake' for demo: Low contrast text for 'sad' mood
            colors = {"background": "#111827", "text": "#334155", "accent": "#312E81"}
            pattern = "Muted/Professional"
        elif mood_label == "mixed":
            colors = {"background": "#F3F4F6", "text": "#1F2937", "accent": "#FB923C"}
            pattern = "High-Contrast/Brutalist"
        else:
            colors = {"background": "#F9FAFB", "text": "#4B5563", "accent": "#86EFAC"}
            pattern = "Minimalist"
            
        return {
            "thought": f"Detected {mood_label} mood from input '{original_text}'. Using {pattern} pattern.",
            "colors": colors,
            "pattern": pattern
        }

    def verify_and_fix(self, plan):
        print("[Agent] Verifying accessibility...")
        bg = plan["colors"]["background"]
        fg = plan["colors"]["text"]
        
        validation = ContrastGuardrail.validate(bg, fg)
        
        if not validation["is_safe"]:
            print(f"[Guardrail] {validation['message']}")
            print("[Agent] Self-Critique: The text color is too similar to the background. Adjusting for readability...")
            # Fix Logic: Darken text for light backgrounds, Lighten for dark
            if bg.startswith("#F") or bg.startswith("#W"):
                plan["colors"]["text"] = "#000000"
            else:
                plan["colors"]["text"] = "#FFFFFF"
            plan["thought"] += " (Auto-corrected for WCAG contrast compliance)"
            return self.verify_and_fix(plan)
        
        print("[Guardrail] PASS: Accessibility standards met.")
        return plan

    def run(self, user_text):
        print("\n" + "="*50)
        print("--- SENTIENT DESIGNER WORKFLOW ---")
        
        # Step 1: Original Mood Analysis
        mood_label = self.mood_machine.predict_label(user_text)
        
        # Step 2: Agentic Planning
        initial_plan = self.plan_design(mood_label, user_text)
        
        # Step 3: Reliability Loop
        final_design = self.verify_and_fix(initial_plan)
        
        print("--- WORKFLOW COMPLETE ---")
        return final_design

if __name__ == "__main__":
    designer = SentientDesigner("src/style_guide.md")
    
    # Demo 1: Trigger the failure and correction loop (Negative Mood)
    result1 = designer.run("I am having a terrible day and everything is awful.")
    print(json.dumps(result1, indent=2))
    
    # Demo 2: Normal operation (Positive Mood)
    result2 = designer.run("Today was absolutely amazing and I love my life!")
    print(json.dumps(result2, indent=2))
