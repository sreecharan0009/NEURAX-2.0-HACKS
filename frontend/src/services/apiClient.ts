import type {
  AccountResponse,
  AnalyzeAccountResponse,
  GenerateEmailResponse,
  GenerateProposalResponse,
  OpportunityAnalysisResponse,
  TokenResponse,
} from "../types/api";

export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

async function apiFetch<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `API error: ${response.status}`);
  }

  return response.json() as Promise<T>;
}

function authHeaders(token: string | null): Record<string, string> {
  if (!token) {
    return {};
  }
  return { Authorization: `Bearer ${token}` };
}

export function register(payload: {
  email: string;
  full_name: string;
  password: string;
}) {
  return apiFetch("/register", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function login(payload: { email: string; password: string }) {
  return apiFetch<TokenResponse>("/login", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function getAccounts(token: string) {
  return apiFetch<AccountResponse[]>("/accounts", {
    method: "GET",
    headers: authHeaders(token),
  });
}

export function analyzeAccount(token: string, account_id: string) {
  return apiFetch<AnalyzeAccountResponse>("/analyze-account", {
    method: "POST",
    headers: authHeaders(token),
    body: JSON.stringify({ account_id }),
  });
}

export function analyzeOpportunity(
  token: string,
  payload: {
    opportunity_id: string;
    stage: string;
    amount: number;
    last_interaction_days: number;
    customer_engagement_score: number;
    competitor_present: boolean;
  }
) {
  return apiFetch<OpportunityAnalysisResponse>("/analyze-opportunity", {
    method: "POST",
    headers: authHeaders(token),
    body: JSON.stringify(payload),
  });
}

export function generateEmail(
  token: string,
  payload: { account_id: string; customer_email: string; tone: string }
) {
  return apiFetch<GenerateEmailResponse>("/generate-email", {
    method: "POST",
    headers: authHeaders(token),
    body: JSON.stringify(payload),
  });
}

export function generateProposal(
  token: string,
  payload: {
    account_id: string;
    opportunity_id: string;
    client_overview: string;
    problem_statement: string;
    proposed_solution: string;
    pricing: string;
    timeline: string;
  }
) {
  return apiFetch<GenerateProposalResponse>("/generate-proposal", {
    method: "POST",
    headers: authHeaders(token),
    body: JSON.stringify(payload),
  });
}
