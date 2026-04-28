import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from designer_agent import SentientDesigner

def run_test_harness():
    designer = SentientDesigner("src/style_guide.md")
    
    test_cases = [
        {"mood": "I am so happy and joyful", "expected": "PASS"},
        {"mood": "I feel very sad and depressed", "expected": "PASS"}, # Should pass after fixing
        {"mood": "I am angry and urgent", "expected": "PASS"},
        {"mood": "Neutral feeling", "expected": "PASS"}
    ]
    
    passed = 0
    total = len(test_cases)
    
    print("\n" + "="*40)
    print("SENTIENT DESIGNER TEST HARNESS")
    print("="*40)
    
    for i, case in enumerate(test_cases):
        print(f"\n[Test {i+1}] Input: {case['mood']}")
        try:
            result = designer.run(case['mood'])
            # Basic validation: Check if colors were generated
            if "colors" in result and "background" in result["colors"]:
                print(f"Result: SUCCESS")
                passed += 1
            else:
                print(f"Result: FAILED (Missing output components)")
        except Exception as e:
            print(f"Result: ERROR ({str(e)})")
            
    print("\n" + "="*40)
    print(f"SUMMARY: {passed}/{total} Tests Passed")
    print(f"Confidence Score: {(passed/total)*100}%")
    print("="*40)

if __name__ == "__main__":
    run_test_harness()
