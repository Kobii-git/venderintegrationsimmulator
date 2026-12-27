import type { ScenarioSummary } from "../../types/api";

interface ScenarioSelectionSectionProps {
  scenarios: ScenarioSummary[];
  selectedIds: string[];
  onToggle: (scenarioId: string) => void;
}

export function ScenarioSelectionSection({
  scenarios,
  selectedIds,
  onToggle,
}: ScenarioSelectionSectionProps) {
  return (
    <section className="form-section" aria-labelledby="scenarios-heading">
      <div id="scenarios-heading" className="section-title">Scenarios <small className="form-hint" role="status">{selectedIds.length} selected</small></div>
      <div className="checkbox-group">
        {scenarios.map((scenario) => (
          <label key={scenario.id} className="checkbox-item">
            <input
              type="checkbox"
              aria-label={`${scenario.display_name} (${scenario.id})`}
              checked={selectedIds.includes(scenario.id)}
              onChange={() => onToggle(scenario.id)}
            />
            <span>{scenario.display_name}</span>
          </label>
        ))}
      </div>
    </section>
  );
}
