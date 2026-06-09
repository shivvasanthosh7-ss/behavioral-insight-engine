import pandas as pd
import numpy as np

class BehavioralInsightEngine:

    def __init__(self, df):
        self.df = df.sort_values("date")

    def detect_trend(self, column):
        if len(self.df) < 14:
            return None

        last7 = self.df[column].tail(7).mean()
        prev7 = self.df[column].iloc[-14:-7].mean()

        if prev7 == 0:
            return None

        change = (last7 - prev7) / prev7

        # Abstain if change too small
        if abs(change) < 0.05:
            return None

        trend = "increased" if change > 0 else "declined"

        # Improved confidence
        confidence = min(1, abs(change) * 3)

        return {
            "type": "trend",
            "metric": column,
            "description": f"{column.replace('_', ' ').title()} has {trend} over the past week",
            "confidence": round(confidence, 2),
            "evidence": f"{prev7:.2f} → {last7:.2f} ({change*100:.1f}%)"
        }

    def detect_anomaly(self, column):
        mean = self.df[column].mean()
        std = self.df[column].std()
        latest = self.df[column].iloc[-1]

        if std == 0:
            return None

        if abs(latest - mean) > 2 * std:
            return {
                "type": "anomaly",
                "metric": column,
                "description": f"Unusual change detected in {column}",
                "confidence": 0.9,
                "evidence": f"value={latest}, mean={mean:.2f}, std={std:.2f}"
            }

        return None


    def combined_behavior_insight(self):
        insights = []

        steps_trend = self.detect_trend("steps")
        sleep_trend = self.detect_trend("sleep_hours")
        screen_trend = self.detect_trend("screen_time_hours")

        if steps_trend and screen_trend:
            if "declined" in steps_trend["description"] and \
               "increased" in screen_trend["description"]:

                insights.append({
                    "type": "behavior_pattern",
                    "metric": "combined",
                    "description": "User shows reduced activity with increased screen exposure",
                    "confidence": 0.8,
                    "evidence": "Decline in steps alongside increase in screen time"
                })

        return insights

    def generate_insights(self):
        insights = []

        
        columns = ["steps", "sleep_hours", "screen_time_hours"]

        for col in columns:
            trend = self.detect_trend(col)
            anomaly = self.detect_anomaly(col)

            if trend:
                insights.append(trend)
            else:
                insights.append({
                    "type": "abstain",
                    "metric": col,
                    "description": f"Insufficient evidence for trend in {col}",
                    "confidence": 0.3,
                    "evidence": "Change too small or insufficient data"
                })

            if anomaly:
                insights.append(anomaly)

        
        insights.extend(self.combined_behavior_insight())

        return insights