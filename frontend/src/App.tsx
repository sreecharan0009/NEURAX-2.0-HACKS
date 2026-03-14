import { Navigate, Route, Routes } from "react-router-dom";

import { ProtectedRoute } from "./components/ProtectedRoute";
import { AppLayout } from "./layouts/AppLayout";
import { AccountInsightsPage } from "./pages/AccountInsightsPage";
import { DashboardPage } from "./pages/DashboardPage";
import { EmailGeneratorPage } from "./pages/EmailGeneratorPage";
import { LoginPage } from "./pages/LoginPage";
import { OpportunityAnalysisPage } from "./pages/OpportunityAnalysisPage";
import { ProposalGeneratorPage } from "./pages/ProposalGeneratorPage";

export function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <AppLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<DashboardPage />} />
        <Route path="accounts" element={<AccountInsightsPage />} />
        <Route path="opportunities" element={<OpportunityAnalysisPage />} />
        <Route path="email" element={<EmailGeneratorPage />} />
        <Route path="proposal" element={<ProposalGeneratorPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
