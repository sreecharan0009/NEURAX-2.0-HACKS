import { NavLink, Outlet, useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

const links = [
  { to: "/", label: "Dashboard" },
  { to: "/accounts", label: "Account Insights" },
  { to: "/opportunities", label: "Opportunity Analysis" },
  { to: "/email", label: "Email Generator" },
  { to: "/proposal", label: "Proposal Generator" },
];

export function AppLayout() {
  const { logout } = useAuth();
  const navigate = useNavigate();

  return (
    <div className="min-h-screen px-4 py-6 sm:px-8">
      <div className="mx-auto max-w-7xl">
        <header className="glass-panel mb-6 p-4 sm:p-5">
          <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <p className="text-xs uppercase tracking-[0.28em] text-ember">Neurax AI CRM</p>
              <h1 className="text-2xl font-bold text-ink">Sales Assistant Command Center</h1>
            </div>
            <button
              className="rounded-xl bg-ink px-4 py-2 text-sm font-semibold text-white transition hover:bg-slate-700"
              onClick={() => {
                logout();
                navigate("/login");
              }}
              type="button"
            >
              Logout
            </button>
          </div>
          <nav className="mt-4 grid gap-2 sm:grid-cols-5">
            {links.map((link) => (
              <NavLink
                key={link.to}
                to={link.to}
                className={({ isActive }) =>
                  `rounded-xl px-3 py-2 text-sm font-medium transition ${
                    isActive ? "bg-ink text-white" : "bg-white/70 text-slate-700 hover:bg-white"
                  }`
                }
              >
                {link.label}
              </NavLink>
            ))}
          </nav>
        </header>
        <main>
          <Outlet />
        </main>
      </div>
    </div>
  );
}
