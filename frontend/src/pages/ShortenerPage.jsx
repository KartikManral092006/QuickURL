import { useMemo, useState } from "react";
import { API_BASE_URL, getStats, getToken, shortenUrl } from "../api";
import { GlowCard } from "@/components/ui/spotlight-card";

const TOKEN_KEY = "shortener_token";
const DISPLAY_API_CLIENT_KEY = "81a79bcccb5c351cfe44e86c0e9fdb87994c1dd983769e835404f77cde473919";
const DISPLAY_API_CLIENT_SECRET = "3ce16a761670be5004946939c53a5f5780a861c0164c08ca462337bb2a3654b7";

export function ShortenerPage() {
  const [apiKey, setApiKey] = useState("");
  const [apiSecret, setApiSecret] = useState("");
  const [token, setToken] = useState(localStorage.getItem(TOKEN_KEY) || "");
  const [longUrl, setLongUrl] = useState("");
  const [customSlug, setCustomSlug] = useState("");
  const [statsCode, setStatsCode] = useState("");
  const [recentShortens, setRecentShortens] = useState([]);
  const [stats, setStats] = useState(null);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [copiedField, setCopiedField] = useState("");

  const isAuthed = Boolean(token);
  const backendLabel = useMemo(() => API_BASE_URL.replace(/^https?:\/\//, ""), []);

  async function handleLogin(event) {
    event.preventDefault();
    setBusy(true);
    setMessage("");
    try {
      const data = await getToken(apiKey.trim(), apiSecret.trim());
      setToken(data.access_token);
      localStorage.setItem(TOKEN_KEY, data.access_token);
      setMessage("Token issued.");
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  function handleLogout() {
    localStorage.removeItem(TOKEN_KEY);
    setToken("");
    setApiKey("");
    setApiSecret("");
    setCopiedField("");
    setMessage("Token cleared.");
  }

  async function handleCopyCredential(value, fieldName) {
    try {
      await navigator.clipboard.writeText(value);
      setCopiedField(fieldName);
      setMessage(`${fieldName} copied.`);
      setTimeout(() => setCopiedField(""), 1400);
    } catch {
      setMessage("Could not copy value. Please copy manually.");
    }
  }

  async function handleShorten(event) {
    event.preventDefault();
    if (!token) {
      setMessage("Generate token first.");
      return;
    }

    setBusy(true);
    setMessage("");
    try {
      const data = await shortenUrl({ token, longUrl: longUrl.trim(), customSlug: customSlug.trim() });
      setRecentShortens((prev) => [data, ...prev].slice(0, 8));
      setStatsCode(data.short_code);
      setLongUrl("");
      setCustomSlug("");
      setMessage("URL shortened successfully.");
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  async function handleStats(event) {
    event.preventDefault();
    if (!token) {
      setMessage("Generate token first.");
      return;
    }

    setBusy(true);
    setMessage("");
    try {
      const data = await getStats({ token, code: statsCode.trim() });
      setStats(data);
      setMessage("Stats fetched.");
    } catch (error) {
      setStats(null);
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="relative min-h-screen w-full overflow-hidden bg-black text-[#f4f1e8]">
      <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_20%_15%,rgba(255,255,255,0.08),transparent_35%),radial-gradient(circle_at_80%_80%,rgba(255,255,255,0.06),transparent_35%)]" />
      <div className="relative mx-auto w-full max-w-6xl px-4 py-8">
      <section className="mb-5 rounded-2xl border border-white/15 bg-white/5 p-5 shadow-sm backdrop-blur-sm">
        <p className="text-xs uppercase tracking-[0.14em] text-[#f4f1e8]/70">QuickURL Dashboard</p>
        <h1 className="mt-2 text-4xl font-semibold">Shorten, Share, Track</h1>
        <p className="mt-2 text-[#f4f1e8]/75">Connected backend: <strong>{backendLabel}</strong></p>
      </section>

      <section className="grid grid-cols-1 gap-4 lg:grid-cols-3">
        <GlowCard customSize glowColor="blue" className="h-full min-h-[420px] w-full rounded-2xl border-white/20 bg-white/5 p-4 backdrop-blur-sm">
        <article>
          <h2 className="text-2xl font-semibold">1) Authenticate</h2>
          <div className="mt-2 inline-flex items-center gap-2 rounded-full border border-white/15 bg-black/30 px-3 py-1 text-xs">
            <span
              className={`h-2 w-2 rounded-full ${isAuthed ? "bg-emerald-400" : "bg-amber-300"}`}
              aria-hidden="true"
            />
            <span>
              Status: {isAuthed ? "Authenticated" : busy ? "Authenticating..." : "Not authenticated"}
            </span>
          </div>
          <form onSubmit={handleLogin} className="mt-3 grid gap-3">
            <label className="grid gap-1 text-sm">
              API Client Key
              <input className="rounded-xl border border-white/20 bg-black/35 p-2.5 text-[#f4f1e8]" value={apiKey} onChange={(e) => setApiKey(e.target.value)} required />
            </label>
            <label className="grid gap-1 text-sm">
              API Client Secret
              <input className="rounded-xl border border-white/20 bg-black/35 p-2.5 text-[#f4f1e8]" type="password" value={apiSecret} onChange={(e) => setApiSecret(e.target.value)} required />
            </label>
            <div className="flex gap-2">
              <button className="flex-1 rounded-xl bg-[#f4f1e8] px-4 py-2 font-medium text-black" disabled={busy} type="submit">Issue Token</button>
              <button className="rounded-xl border border-white/20 px-4 py-2 text-[#f4f1e8]" disabled={busy} type="button" onClick={handleLogout}>Clear</button>
            </div>
          </form>

          <div className="mt-4 grid gap-2 text-xs">
            <div className="rounded-xl border border-white/15 bg-black/30 p-2.5">
              <p className="mb-1 text-[#f4f1e8]/70">API_CLIENT_KEY</p>
              <div className="flex items-center gap-2">
                <code className="flex-1 break-all text-[#f4f1e8]">{DISPLAY_API_CLIENT_KEY}</code>
                <button
                  type="button"
                  className="rounded-lg border border-white/20 px-2 py-1 text-[11px] text-[#f4f1e8]"
                  onClick={() => handleCopyCredential(DISPLAY_API_CLIENT_KEY, "API_CLIENT_KEY")}
                >
                  {copiedField === "API_CLIENT_KEY" ? "Copied" : "Copy"}
                </button>
              </div>
            </div>

            <div className="rounded-xl border border-white/15 bg-black/30 p-2.5">
              <p className="mb-1 text-[#f4f1e8]/70">API_CLIENT_SECRET</p>
              <div className="flex items-center gap-2">
                <code className="flex-1 break-all text-[#f4f1e8]">{DISPLAY_API_CLIENT_SECRET}</code>
                <button
                  type="button"
                  className="rounded-lg border border-white/20 px-2 py-1 text-[11px] text-[#f4f1e8]"
                  onClick={() => handleCopyCredential(DISPLAY_API_CLIENT_SECRET, "API_CLIENT_SECRET")}
                >
                  {copiedField === "API_CLIENT_SECRET" ? "Copied" : "Copy"}
                </button>
              </div>
            </div>
          </div>
        </article>
        </GlowCard>

        <GlowCard customSize glowColor="purple" className="h-full min-h-[420px] w-full rounded-2xl border-white/20 bg-white/5 p-4 backdrop-blur-sm">
        <article>
          <h2 className="text-2xl font-semibold">2) Shorten URL</h2>
          <form onSubmit={handleShorten} className="mt-3 grid gap-3">
            <label className="grid gap-1 text-sm">
              Long URL
              <input className="rounded-xl border border-white/20 bg-black/35 p-2.5 text-[#f4f1e8]" value={longUrl} onChange={(e) => setLongUrl(e.target.value)} required />
            </label>
            <label className="grid gap-1 text-sm">
              Custom Slug (optional)
              <input className="rounded-xl border border-white/20 bg-black/35 p-2.5 text-[#f4f1e8]" value={customSlug} onChange={(e) => setCustomSlug(e.target.value)} />
            </label>
            <button className="rounded-xl bg-[#f4f1e8] px-4 py-2 font-medium text-black" disabled={!isAuthed || busy} type="submit">Create Short Link</button>
          </form>

          <ul className="mt-4 grid gap-2">
            {recentShortens.map((item) => (
              <li key={item.id} className="rounded-xl border border-white/15 bg-black/30 p-2.5 text-sm">
                <a className="font-semibold text-[#f4f1e8] hover:underline" href={item.short_url} rel="noreferrer" target="_blank">{item.short_url}</a>
                <p className="mt-1 break-all text-xs text-[#f4f1e8]/70">{item.long_url}</p>
              </li>
            ))}
          </ul>
        </article>
        </GlowCard>

        <GlowCard customSize glowColor="orange" className="h-full min-h-[420px] w-full rounded-2xl border-white/20 bg-white/5 p-4 backdrop-blur-sm">
        <article>
          <h2 className="text-2xl font-semibold">3) Check Stats</h2>
          <form onSubmit={handleStats} className="mt-3 grid gap-3">
            <label className="grid gap-1 text-sm">
              Short Code
              <input className="rounded-xl border border-white/20 bg-black/35 p-2.5 text-[#f4f1e8]" value={statsCode} onChange={(e) => setStatsCode(e.target.value)} required />
            </label>
            <button className="rounded-xl bg-[#f4f1e8] px-4 py-2 font-medium text-black" disabled={!isAuthed || busy} type="submit">Fetch Stats</button>
          </form>

          {stats && (
            <div className="mt-4 rounded-xl border border-white/15 bg-black/30 p-3 text-sm">
              <p><strong>Code:</strong> {stats.short_code}</p>
              <p><strong>Total Clicks:</strong> {stats.total_clicks}</p>
              <p><strong>Last Click:</strong> {stats.last_click_at || "N/A"}</p>
            </div>
          )}
        </article>
        </GlowCard>
      </section>

      {message && <p className="mt-5 rounded-xl border border-white/15 bg-white/10 p-3 text-sm text-[#f4f1e8]">{message}</p>}
      </div>
    </main>
  );
}
