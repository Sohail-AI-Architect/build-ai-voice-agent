/** Auth API client helpers for signup/signin/signout/session checks. */
export type AuthUser = { id: string; name: string; email: string };

const API = (process.env.NEXT_PUBLIC_BACKEND_URL || "https://backend-three-neon-55.vercel.app").trim().replace(/\/+$/, "");

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const res = await fetch(`${API}${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", ...(init.headers || {}) },
    credentials: "include",
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const msg = (data && (data.detail || data.message)) || `Request failed (${res.status})`;
    throw new Error(typeof msg === "string" ? msg : "Request failed");
  }
  return data as T;
}

export async function signup(name: string, email: string, password: string) {
  return request<{ ok: boolean; user: AuthUser }>("/api/auth/signup", {
    method: "POST",
    body: JSON.stringify({ name, email, password }),
  });
}

export async function signin(email: string, password: string) {
  return request<{ ok: boolean; user: AuthUser }>("/api/auth/signin", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}

export async function me() {
  return request<{ ok: boolean; user: AuthUser }>("/api/auth/me", { method: "GET" });
}

export async function signout() {
  return request<{ ok: boolean }>("/api/auth/signout", { method: "POST" });
}

