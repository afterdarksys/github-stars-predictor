#!/usr/bin/env python3
import argparse
import sys

# Ensure backend directory is in path if run from elsewhere
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ml_model import get_baseline_prediction
from ai_analyzer import analyze_repository_concept

def main():
    parser = argparse.ArgumentParser(description="AI-Fueled GitHub Stars Predictor CLI")
    parser.add_argument("--name", required=True, help="Repository Name")
    parser.add_argument("--desc", required=True, help="Repository Description")
    parser.add_argument("--topics", default="", help="Comma-separated topics")
    parser.add_argument("--no-readme", action="store_true", help="Set if the repository does NOT have a README")
    
    args = parser.parse_args()
    
    topics = [t.strip() for t in args.topics.split(",")] if args.topics else []
    
    repo_data = {
        "name": args.name,
        "description": args.desc,
        "topics": topics,
        "has_readme": not args.no_readme
    }
    
    print(f"\\nAnalyzing '{args.name}'...")
    
    # ML Baseline
    baseline = get_baseline_prediction(repo_data)
    
    # AI Analysis
    ai_result = analyze_repository_concept(repo_data)
    
    multiplier = ai_result["multiplier"]
    final_stars = int(baseline * multiplier)
    
    print("\\n" + "="*50)
    print(f"🌟 PREDICTED STARS: {final_stars:,}")
    print("="*50)
    print(f"📊 ML Baseline: {int(baseline):,} stars")
    print(f"🧠 AI Virality Multiplier: {multiplier:.2f}x")
    print(f"ℹ️  AI Status: {'Active (Provider Used)' if ai_result['ai_used'] else 'Simulated Fallback'}")
    print(f"\\n💡 AI Explanation:\\n{ai_result['explanation']}")
    print("="*50 + "\\n")

if __name__ == "__main__":
    main()
