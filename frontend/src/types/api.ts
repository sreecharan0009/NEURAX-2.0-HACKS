export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface AccountResponse {
  salesforce_id: string;
  name: string;
  industry: string;
  annual_revenue: number;
  engagement_summary: string;
}

export interface AnalyzeAccountResponse {
  account_id: string;
  insight: string;
}

export interface OpportunityAnalysisResponse {
  win_probability: number;
  risk_factors: string[];
  deal_health_score: number;
  summary: string;
}

export interface GenerateEmailResponse {
  subject: string;
  body: string;
}

export interface GenerateProposalResponse {
  proposal_markdown: string;
}
