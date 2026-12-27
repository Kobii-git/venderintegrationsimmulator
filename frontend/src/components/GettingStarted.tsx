import { Link } from "react-router-dom";
import { Icon } from "./Icon";

function EventPath() {
  return (
    <svg className="event-path" viewBox="0 0 340 180" fill="none" aria-hidden="true">
      <defs>
        <pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">
          <circle cx="7" cy="7" r="1" fill="#98c7bc" />
        </pattern>
      </defs>
      <rect width="340" height="180" fill="url(#dots)" />
      <g stroke="#5ba899" strokeWidth="2">
        <path d="M80 42h18c34 0 20 48 55 48M80 138h18c34 0 20-48 55-48M61 90h219" />
        <circle cx="115" cy="90" r="4" fill="white" /><circle cx="235" cy="90" r="4" fill="white" />
      </g>
      {[26, 74, 122].map((y, i) => (
        <g key={y} transform={`translate(${i === 1 ? 16 : 36} ${y})`}>
          <rect width="56" height="32" rx="7" fill="white" stroke="#85b9af" />
          <circle cx="13" cy="16" r="3" fill="#139281" />
          <path d="M23 13h22m-22 6h14" stroke="#789398" strokeWidth="2" strokeLinecap="round" />
        </g>
      ))}
      <rect x="139" y="55" width="70" height="70" rx="20" fill="#096d63" stroke="#d4eee7" strokeWidth="7" />
      <path d="m174 74 17 9-17 9-17-9 17-9Zm-17 16 17 9 17-9m-34 7 17 9 17-9" stroke="white" strokeWidth="2.5" strokeLinejoin="round" strokeLinecap="round" />
      <rect x="259" y="64" width="52" height="52" rx="14" fill="white" stroke="#85b9af" />
      <path d="m274 90 7 7 14-15" stroke="#097568" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}

const tasks = [
  { to: "/raw-logs", icon: "code", title: "Generate a sample log", hint: "Preview a vendor event without sending it." },
  { to: "/lab", icon: "lab", title: "Build a log lab", hint: "Send from multiple devices or replay a dataset." },
  { to: "/uploads", icon: "upload", title: "Upload logs to Azure", hint: "Validate a file and track its delivery." },
] as const;

export function GettingStarted() {
  return (
    <section className="getting-started" aria-labelledby="empty-heading">
      <div className="first-simulation">
        <div>
          <h2 id="empty-heading">Create your first simulation</h2>
          <p>Send events to a webhook or Syslog receiver, or set up a mock API for your collector to poll.</p>
          <Link className="btn btn-primary" to="/simulations/new"><Icon name="plus" />New simulation</Link>
        </div>
        <EventPath />
      </div>
      <h2>Log tools</h2>
      <div className="task-list">
        {tasks.map(({ to, icon, title, hint }) => (
          <Link key={to} to={to} className="task-link">
            <span className="empty-mark"><Icon name={icon} /></span>
            <span><strong>{title}</strong><small>{hint}</small></span>
            <Icon name="arrow" />
          </Link>
        ))}
      </div>
      <Link className="guide-shortcut" to="/guides"><Icon name="book" />Explore deployment guides</Link>
    </section>
  );
}
