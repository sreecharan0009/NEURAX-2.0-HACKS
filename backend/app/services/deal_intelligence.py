from dataclasses import dataclass


@dataclass
class DealHealthInput:
    stage: str
    last_interaction_days: int
    customer_engagement_score: float
    competitor_present: bool


class DealIntelligenceService:
    STAGE_WEIGHT = {
        "Prospecting": 35,
        "Qualification": 45,
        "Needs Analysis": 55,
        "Value Proposition": 62,
        "Proposal/Price Quote": 70,
        "Negotiation/Review": 78,
        "Closed Won": 100,
        "Closed Lost": 0,
    }

    def calculate_deal_health_score(self, deal: DealHealthInput) -> float:
        stage_score = self.STAGE_WEIGHT.get(deal.stage, 40)

        interaction_penalty = min(deal.last_interaction_days * 1.5, 30)
        engagement_bonus = max(min(deal.customer_engagement_score, 100), 0) * 0.2
        competitor_penalty = 12 if deal.competitor_present else 0

        score = stage_score - interaction_penalty + engagement_bonus - competitor_penalty
        return max(0.0, min(100.0, round(score, 2)))
