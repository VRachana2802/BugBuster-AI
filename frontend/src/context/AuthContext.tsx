import { createContext, ReactNode, useContext, useState } from "react";
import { api, getToken, setToken } from "../services/api";

interface AuthCtx {
  authed: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => void;
}

const Ctx = createContext<AuthCtx | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [authed, setAuthed] = useState(!!getToken());

  const login = async (email: string, password: string) => {
    const { access_token } = await api.login(email, password);
    setToken(access_token);
    setAuthed(true);
  };
  const register = async (email: string, password: string) => {
    await api.register(email, password);
    await login(email, password);
  };
  const logout = () => {
    setToken(null);
    setAuthed(false);
  };

  return <Ctx.Provider value={{ authed, login, register, logout }}>{children}</Ctx.Provider>;
}

export const useAuth = () => {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
};
