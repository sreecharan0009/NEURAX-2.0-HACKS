import { FormEvent, useState } from "react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";
import { login, register } from "../services/apiClient";

export function LoginPage() {
  const navigate = useNavigate();
  const { login: applyLogin } = useAuth();
  const [isRegisterMode, setIsRegisterMode] = useState(false);
  const [email, setEmail] = useState("");
  const [fullName, setFullName] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setError("");
    setLoading(true);

    try {
      if (isRegisterMode) {
        await register({
          email,
          full_name: fullName,
          password,
        });
      }
      const token = await login({ email, password });
      applyLogin(token.access_token);
      navigate("/");
    } catch (submitError) {
      setError(submitError instanceof Error ? submitError.message : "Unable to authenticate");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center px-4 py-10">
      <div className="glass-panel page-entrance w-full max-w-md p-7">
        <p className="text-xs uppercase tracking-[0.28em] text-ember">Neurax Sales Cloud</p>
        <h2 className="mt-2 text-2xl font-bold text-ink">{isRegisterMode ? "Create account" : "Welcome back"}</h2>

        <form className="mt-6 space-y-4" onSubmit={onSubmit}>
          {isRegisterMode && (
            <input
              className="w-full rounded-xl border border-slate-200 px-4 py-3 text-sm focus:border-lagoon focus:outline-none"
              placeholder="Full name"
              value={fullName}
              onChange={(event) => setFullName(event.target.value)}
            />
          )}
          <input
            className="w-full rounded-xl border border-slate-200 px-4 py-3 text-sm focus:border-lagoon focus:outline-none"
            placeholder="Work email"
            type="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
          />
          <input
            className="w-full rounded-xl border border-slate-200 px-4 py-3 text-sm focus:border-lagoon focus:outline-none"
            placeholder="Password"
            type="password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
          />

          {error && <p className="rounded-xl bg-red-50 px-3 py-2 text-sm text-red-700">{error}</p>}

          <button
            className="w-full rounded-xl bg-ink px-4 py-3 text-sm font-semibold text-white transition hover:bg-slate-700 disabled:cursor-not-allowed disabled:opacity-70"
            type="submit"
            disabled={loading}
          >
            {loading ? "Please wait..." : isRegisterMode ? "Register and Login" : "Login"}
          </button>
        </form>

        <button
          className="mt-4 text-sm font-medium text-lagoon"
          type="button"
          onClick={() => setIsRegisterMode((current) => !current)}
        >
          {isRegisterMode ? "Already have an account? Login" : "Need an account? Register"}
        </button>
      </div>
    </div>
  );
}
