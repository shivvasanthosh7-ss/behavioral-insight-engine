from utils import load_data
from engine import BehavioralInsightEngine

def main():
    df = load_data("Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv")

    engine = BehavioralInsightEngine(df)
    insights = engine.generate_insights()

    print("\n=== Behavioral Insights ===\n")
    for ins in insights:
        print(f"Insight: {ins['description']}")
        print(f"Confidence: {ins['confidence']}")
        print(f"Evidence: {ins['evidence']}")
        print("-" * 50)

if __name__ == "__main__":
    main()

    