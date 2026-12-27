import { Suspense, useEffect, useRef, useState } from "react";
import { Link, Outlet, useLocation } from "react-router-dom";
import { get } from "../api/client";
import { Icon } from "./Icon";
import { LoadingState } from "./LoadingState";

const groups = [
  { label: "Workspace", links: [
    { to: "/", label: "Simulations", icon: "layers" as const },
    { to: "/lab", label: "Log Lab", icon: "lab" as const },
  ] },
  { label: "Log tools", links: [
    { to: "/raw-logs", label: "Generate raw log", icon: "code" as const },
    { to: "/uploads", label: "Upload logs", icon: "upload" as const },
  ] },
  { label: "Activity & help", links: [
    { to: "/inbound-requests", label: "Inbound Requests", icon: "activity" as const },
    { to: "/guides", label: "Deployment Guides", icon: "book" as const },
  ] },
];

export function Layout() {
  const location = useLocation();
  const [menuOpen, setMenuOpen] = useState(false);
  const [version, setVersion] = useState("");
  useEffect(() => {
    void get<{ version: string }>("/version").then((data) => setVersion(data.version)).catch(() => setVersion(""));
  }, []);
  const menuButton = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    setMenuOpen(false);
    const page = location.pathname === "/simulations/new" ? "New simulation"
      : groups.flatMap<{ to: string; label: string }>((group) => group.links).find(({ to }) => to !== "/" && location.pathname.startsWith(to))?.label ?? "Simulations";
    document.title = page + " · Integration Simulator";
  }, [location.pathname, location.search]);

  return (
    <div className="layout" onKeyDown={(event) => {
      if (event.key === "Escape" && menuOpen) {
        setMenuOpen(false);
        menuButton.current?.focus();
      }
    }}>
      <a className="skip-link" href="#main-content">Skip to content</a>
      <header className="mobile-topbar">
        <Link to="/" className="mobile-brand">Integration Simulator</Link>
        <button type="button" className="btn" ref={menuButton} aria-expanded={menuOpen}
          aria-controls="app-sidebar" onClick={() => setMenuOpen(!menuOpen)}>
          <Icon name={menuOpen ? "close" : "menu"} />{menuOpen ? "Close menu" : "Menu"}
        </button>
      </header>
      <aside className={`sidebar ${menuOpen ? "is-open" : ""}`} id="app-sidebar">
        <Link to="/" className="sidebar-brand">
          <span className="brand-mark"><Icon name="layers" /></span>
          <span>Integration<span className="brand-second-line">Simulator</span></span>
        </Link>
        <nav aria-label="Main navigation">
          {groups.map((group) => (
            <div className="nav-group" key={group.label}>
              <p className="nav-group-label">{group.label}</p>
              {group.links.map((link) => {
                const active = link.to === "/"
                  ? location.pathname === "/" || location.pathname.startsWith("/simulations")
                  : location.pathname.startsWith(link.to);
                return (
                  <Link key={link.to} to={link.to} aria-current={active ? "page" : undefined}
                    onClick={() => {
                      if (menuOpen) requestAnimationFrame(() => document.getElementById("main-content")?.focus());
                    }} className={`nav-link ${active ? "active" : ""}`}>
                    <Icon name={link.icon} />{link.label}
                  </Link>
                );
              })}
            </div>
          ))}
        </nav>
        {version && <div className="sidebar-footer">Integration Simulator · v{version}</div>}
      </aside>
      <div className="workspace">
        <main className="main" id="main-content" tabIndex={-1}><Suspense fallback={<LoadingState label="Loading workspace…" />}><Outlet /></Suspense></main>
      </div>
    </div>
  );
}
