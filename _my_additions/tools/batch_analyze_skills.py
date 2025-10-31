#!/usr/bin/env python3
"""
Batch Skills Analyzer

Analyzes multiple skills at once and generates a comparative dashboard.

Usage:
    python batch_analyze_skills.py <skills-directory> [--framework-path <path>]
    python batch_analyze_skills.py ../../document-skills --framework-path ~/.claude
    python batch_analyze_skills.py ../.. --framework-path ~/.claude  # Analyze all
"""

import sys
import json
from pathlib import Path
from typing import List, Dict
from analyze_skill_integration import SkillAnalyzer


class BatchAnalyzer:
    """Batch analysis of multiple skills"""

    def __init__(self, base_path: Path, framework_path: Path = None):
        self.base_path = Path(base_path)
        self.framework_path = framework_path
        self.results = []

    def find_skills(self) -> List[Path]:
        """Find all SKILL.md files in directory tree"""
        skills = []
        for skill_md in self.base_path.rglob("SKILL.md"):
            skills.append(skill_md.parent)
        return sorted(skills, key=lambda x: x.name)

    def analyze_all(self):
        """Analyze all found skills"""
        skills = self.find_skills()
        print(f"🔍 Found {len(skills)} skills to analyze\n")
        print("=" * 70)

        for skill_path in skills:
            print(f"\n📦 Analyzing: {skill_path.name}")
            print("-" * 70)

            try:
                analyzer = SkillAnalyzer(skill_path, self.framework_path)
                result = analyzer.analyze()
                self.results.append(result)
            except Exception as e:
                print(f"❌ Error analyzing {skill_path.name}: {e}")

        print("\n" + "=" * 70)
        print("✅ Analysis complete\n")

    def generate_dashboard(self):
        """Generate comparative dashboard"""
        print("\n" + "=" * 70)
        print("📊 SKILLS INTEGRATION DASHBOARD")
        print("=" * 70)

        # Sort by integration score
        sorted_results = sorted(
            self.results,
            key=lambda x: x['integration_score'],
            reverse=True
        )

        # Summary table
        print(f"\n{'Skill':<25} {'Score':<10} {'Tokens':<15} {'Conflicts':<12} {'Status':<15}")
        print("-" * 70)

        for result in sorted_results:
            name = result['skill_name'][:24]
            score = result['integration_score']
            tokens = result['token_analysis']['total']
            conflicts = len(result['conflicts'])

            # Status indicator
            if score >= 80:
                status = "✅ Excellent"
            elif score >= 60:
                status = "⚡ Good"
            elif score >= 40:
                status = "⚠️  Needs Work"
            else:
                status = "🔴 Issues"

            print(f"{name:<25} {score:<10} {tokens:<15,} {conflicts:<12} {status:<15}")

        # Statistics
        print("\n" + "=" * 70)
        print("📈 STATISTICS")
        print("=" * 70)

        total_skills = len(self.results)
        avg_score = sum(r['integration_score'] for r in self.results) / total_skills
        total_tokens = sum(r['token_analysis']['total'] for r in self.results)
        avg_tokens = total_tokens / total_skills
        total_conflicts = sum(len(r['conflicts']) for r in self.results)

        print(f"\nTotal Skills Analyzed: {total_skills}")
        print(f"Average Integration Score: {avg_score:.1f}/100")
        print(f"Total Token Impact: ~{total_tokens:,} tokens")
        print(f"Average Tokens per Skill: ~{avg_tokens:,.0f} tokens")
        print(f"Total Conflicts Found: {total_conflicts}")

        # Token distribution
        print("\n" + "-" * 70)
        print("Token Distribution:")
        low = sum(1 for r in self.results if r['token_analysis']['total'] < 5000)
        medium = sum(1 for r in self.results if 5000 <= r['token_analysis']['total'] < 15000)
        high = sum(1 for r in self.results if r['token_analysis']['total'] >= 15000)
        print(f"  Low (<5K):    {low} skills")
        print(f"  Medium (5-15K): {medium} skills")
        print(f"  High (>15K):  {high} skills")

        # Conflict analysis
        print("\n" + "-" * 70)
        print("Conflict Severity Distribution:")
        high_severity = sum(
            1 for r in self.results
            for c in r['conflicts']
            if c['severity'] == 'HIGH'
        )
        medium_severity = sum(
            1 for r in self.results
            for c in r['conflicts']
            if c['severity'] == 'MEDIUM'
        )
        low_severity = sum(
            1 for r in self.results
            for c in r['conflicts']
            if c['severity'] == 'LOW'
        )
        print(f"  🔴 High:   {high_severity}")
        print(f"  🟡 Medium: {medium_severity}")
        print(f"  🟢 Low:    {low_severity}")

        # Recommendations
        print("\n" + "=" * 70)
        print("💡 TOP RECOMMENDATIONS")
        print("=" * 70)

        # Find skills needing optimization
        needs_optimization = [
            r for r in sorted_results
            if r['token_analysis']['total'] > 20000
        ]
        if needs_optimization:
            print("\n🔧 Token Optimization Needed:")
            for r in needs_optimization[:3]:
                tokens = r['token_analysis']['total']
                print(f"  • {r['skill_name']}: ~{tokens:,} tokens")

        # Find skills with critical conflicts
        critical_conflicts = [
            r for r in sorted_results
            if any(c['severity'] == 'HIGH' for c in r['conflicts'])
        ]
        if critical_conflicts:
            print("\n⚠️  Critical Conflicts to Resolve:")
            for r in critical_conflicts[:3]:
                high_conflicts = [c for c in r['conflicts'] if c['severity'] == 'HIGH']
                print(f"  • {r['skill_name']}: {len(high_conflicts)} high-severity conflicts")

        # Best candidates for auto-activation
        best_candidates = [
            r for r in sorted_results
            if r['integration_score'] >= 70 and r['token_analysis']['total'] < 10000
        ]
        if best_candidates:
            print("\n✨ Best Candidates for Auto-Activation:")
            for r in best_candidates[:5]:
                print(f"  • {r['skill_name']} (score: {r['integration_score']}/100)")

        # Context window simulation
        print("\n" + "=" * 70)
        print("🧮 CONTEXT WINDOW SIMULATION")
        print("=" * 70)

        print("\nScenario 1: All Skills Loaded Simultaneously")
        total_with_framework = 15000 + total_tokens  # 15K for framework
        percentage = (total_with_framework / 200000) * 100
        print(f"  Framework: ~15,000 tokens")
        print(f"  All Skills: ~{total_tokens:,} tokens")
        print(f"  Total: ~{total_with_framework:,} tokens ({percentage:.1f}%)")
        if percentage > 75:
            print(f"  🔴 CRITICAL - High context pressure!")
        elif percentage > 50:
            print(f"  ⚠️  WARNING - Consider selective loading")
        else:
            print(f"  ✅ OK - Manageable context usage")

        print("\nScenario 2: Framework + Top 3 Most Used Skills")
        top_3_tokens = sum(
            r['token_analysis']['total']
            for r in sorted_results[:3]
        )
        total_top3 = 15000 + top_3_tokens
        percentage_top3 = (total_top3 / 200000) * 100
        print(f"  Framework: ~15,000 tokens")
        print(f"  Top 3 Skills: ~{top_3_tokens:,} tokens")
        print(f"  Total: ~{total_top3:,} tokens ({percentage_top3:.1f}%)")
        if percentage_top3 < 30:
            print(f"  ✅ OPTIMAL - Good balance")

        print("\nScenario 3: Auto-Activation (Load on Demand)")
        avg_active_skills = 1.5  # Average 1-2 skills active at once
        avg_active_tokens = avg_tokens * avg_active_skills
        total_auto = 15000 + avg_active_tokens
        percentage_auto = (total_auto / 200000) * 100
        print(f"  Framework: ~15,000 tokens")
        print(f"  Active Skills (avg): ~{avg_active_tokens:,.0f} tokens")
        print(f"  Total: ~{total_auto:,.0f} tokens ({percentage_auto:.1f}%)")
        print(f"  ✅ RECOMMENDED - Efficient context usage")

        print()

    def export_dashboard(self, output_path: Path = None):
        """Export dashboard data to JSON"""
        if output_path is None:
            output_path = self.base_path / "skills_dashboard.json"

        dashboard_data = {
            "total_skills": len(self.results),
            "average_score": sum(r['integration_score'] for r in self.results) / len(self.results),
            "total_tokens": sum(r['token_analysis']['total'] for r in self.results),
            "total_conflicts": sum(len(r['conflicts']) for r in self.results),
            "skills": self.results
        }

        with open(output_path, 'w') as f:
            json.dump(dashboard_data, f, indent=2)

        print(f"📁 Dashboard exported to: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python batch_analyze_skills.py <skills-directory> [--framework-path <path>]")
        print("\nExamples:")
        print("  python batch_analyze_skills.py ../../document-skills")
        print("  python batch_analyze_skills.py ../.. --framework-path ~/.claude")
        sys.exit(1)

    base_path = sys.argv[1]
    framework_path = None

    # Parse optional framework path
    if "--framework-path" in sys.argv:
        idx = sys.argv.index("--framework-path")
        if idx + 1 < len(sys.argv):
            framework_path = sys.argv[idx + 1]

    # Run batch analysis
    analyzer = BatchAnalyzer(base_path, framework_path)
    analyzer.analyze_all()
    analyzer.generate_dashboard()
    analyzer.export_dashboard()


if __name__ == "__main__":
    main()
