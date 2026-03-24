from src.models.insight_schema import InterviewInsights
from src.models.feature_schema import FeatureRecommendations
from src.models.prd_schema import PRDDocument


def render_insights_markdown(insights: InterviewInsights) -> str:
    lines = ["# Interview Insights\n"]

    lines.append(f"**Summary:** {insights.summary}\n")

    lines.append("## Pain Points\n")
    for i, pp in enumerate(insights.pain_points, 1):
        lines.append(f"### {i}. {pp.description}")
        lines.append(f"- **Severity:** {pp.severity}")
        for q in pp.quotes:
            lines.append(f'- > "{q}"')
        lines.append("")

    lines.append("## User Goals\n")
    for g in insights.user_goals:
        lines.append(f"- **{g.description}** — {g.context}")
    lines.append("")

    lines.append("## Current Workarounds\n")
    for w in insights.current_workarounds:
        lines.append(f"- {w}")
    lines.append("")

    lines.append("## Unmet Needs\n")
    for n in insights.unmet_needs:
        lines.append(f"- {n}")
    lines.append("")

    lines.append("## Key Quotes\n")
    for q in insights.key_quotes:
        lines.append(f'> "{q}"\n')

    return "\n".join(lines)


def render_features_markdown(features: FeatureRecommendations) -> str:
    lines = ["# Feature Recommendations\n"]
    lines.append(f"**Reasoning:** {features.reasoning}\n")

    for i, f in enumerate(features.candidates, 1):
        tag = ["🟢 Conservative", "🟡 Balanced", "🔴 Ambitious"][i - 1]
        lines.append(f"## Option {i}: {f.name}  ({tag})")
        lines.append(f"- **Problem solved:** {f.problem_solved}")
        lines.append(f"- **Mechanism:** {f.mechanism}")
        lines.append(f"- **Expected impact:** {f.expected_impact}")
        lines.append(f"- **Effort:** {f.effort}")
        lines.append("- **Evidence:**")
        for e in f.evidence:
            lines.append(f'  - > "{e}"')
        lines.append("")

    return "\n".join(lines)


def render_prd_markdown(prd: PRDDocument) -> str:
    lines = [f"# PRD: {prd.feature_title}\n"]

    lines.append("## 1. Problem Statement\n")
    lines.append(prd.problem_statement + "\n")

    lines.append("## 2. Interview Evidence\n")
    for q in prd.interview_evidence:
        lines.append(f'> "{q}"\n')

    lines.append("## 3. Target User & Scenario\n")
    lines.append(prd.target_user_scenario + "\n")

    lines.append("## 4. Proposed Solution\n")
    lines.append(prd.proposed_solution + "\n")

    lines.append("## 5. Scope\n")
    lines.append("### In Scope")
    for s in prd.scope_in:
        lines.append(f"- {s}")
    lines.append("\n### Out of Scope")
    for s in prd.scope_out:
        lines.append(f"- {s}")
    lines.append("")

    lines.append("## 6. Requirements\n")
    lines.append("| ID | Description | Priority |")
    lines.append("|---|---|---|")
    for r in prd.requirements:
        lines.append(f"| {r.id} | {r.description} | {r.priority} |")
    lines.append("")

    lines.append("## 7. Success Metrics\n")
    lines.append("| Metric | Target | Measurement |")
    lines.append("|---|---|---|")
    for m in prd.success_metrics:
        lines.append(f"| {m.metric} | {m.target} | {m.measurement} |")
    lines.append("")

    lines.append("## 8. Risks & Open Questions\n")
    for r in prd.risks:
        lines.append(f"- **{r.description}**")
        lines.append(f"  - Mitigation: {r.mitigation}")
    lines.append("")

    return "\n".join(lines)
