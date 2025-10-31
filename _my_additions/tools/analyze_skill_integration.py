#!/usr/bin/env python3
"""
Skill Integration Analyzer

Analyzes skills for:
1. Token usage estimation
2. Conflict detection with SuperClaude framework
3. Integration readiness assessment
4. Performance impact prediction

Usage:
    python analyze_skill_integration.py <skill-path> [--framework-path <path>]
    python analyze_skill_integration.py ../pdf --framework-path ~/.claude
"""

import sys
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import json


class SkillAnalyzer:
    """Analyzes skills for integration with SuperClaude framework"""

    def __init__(self, skill_path: Path, framework_path: Optional[Path] = None):
        self.skill_path = Path(skill_path)
        self.framework_path = Path(framework_path) if framework_path else None
        self.results = {
            "skill_name": self.skill_path.name,
            "token_analysis": {},
            "conflicts": [],
            "recommendations": [],
            "integration_score": 0
        }

    def analyze(self) -> Dict:
        """Run complete analysis"""
        print(f"🔍 Analyzing skill: {self.skill_path.name}\n")

        # 1. Token Analysis
        self.analyze_tokens()

        # 2. Conflict Detection
        if self.framework_path:
            self.detect_conflicts()
        else:
            print("⚠️  Framework path not provided - skipping conflict detection\n")

        # 3. Calculate Integration Score
        self.calculate_integration_score()

        # 4. Generate Recommendations
        self.generate_recommendations()

        return self.results

    def analyze_tokens(self):
        """Estimate token usage for skill"""
        print("📊 Token Usage Analysis:")
        print("-" * 50)

        token_counts = {
            "metadata": 0,
            "skill_md": 0,
            "references": 0,
            "scripts": 0,
            "total": 0
        }

        # SKILL.md analysis
        skill_md = self.skill_path / "SKILL.md"
        if skill_md.exists():
            content = skill_md.read_text()

            # Extract frontmatter
            frontmatter_match = re.match(r'^---\n(.*?)\n---\n(.*)$', content, re.DOTALL)
            if frontmatter_match:
                frontmatter = frontmatter_match.group(1)
                body = frontmatter_match.group(2)

                # Rough token estimation (1 token ≈ 4 characters)
                token_counts["metadata"] = len(frontmatter) // 4
                token_counts["skill_md"] = len(body) // 4

        # References analysis
        references_dir = self.skill_path / "references"
        if references_dir.exists():
            for ref_file in references_dir.rglob("*.md"):
                content = ref_file.read_text()
                tokens = len(content) // 4
                token_counts["references"] += tokens
                print(f"  📄 {ref_file.name}: ~{tokens:,} tokens")

        # Scripts analysis (usually not loaded into context)
        scripts_dir = self.skill_path / "scripts"
        if scripts_dir.exists():
            for script_file in scripts_dir.rglob("*.py"):
                content = script_file.read_text()
                tokens = len(content) // 4
                token_counts["scripts"] += tokens

        token_counts["total"] = (
            token_counts["metadata"] +
            token_counts["skill_md"] +
            token_counts["references"]
        )

        print(f"\n  Metadata (always loaded):     ~{token_counts['metadata']:,} tokens")
        print(f"  SKILL.md body (on trigger):   ~{token_counts['skill_md']:,} tokens")
        print(f"  References (on-demand):       ~{token_counts['references']:,} tokens")
        print(f"  Scripts (executed, not read): ~{token_counts['scripts']:,} tokens")
        print(f"  {'─' * 40}")
        print(f"  Total Context Impact:         ~{token_counts['total']:,} tokens")

        # Calculate percentage of 200K context window
        percentage = (token_counts['total'] / 200000) * 100
        print(f"  Context Window Usage:         {percentage:.1f}%")

        # Warning levels
        if percentage > 20:
            print(f"  ⚠️  HIGH - May cause context pressure")
        elif percentage > 10:
            print(f"  ⚡ MODERATE - Consider --uc compression")
        else:
            print(f"  ✅ LOW - Minimal impact")

        print()
        self.results["token_analysis"] = token_counts

    def detect_conflicts(self):
        """Detect potential conflicts with SuperClaude framework"""
        print("🔎 Conflict Detection:")
        print("-" * 50)

        conflicts_found = []

        # Read SKILL.md
        skill_md = self.skill_path / "SKILL.md"
        if not skill_md.exists():
            print("  ❌ SKILL.md not found\n")
            return

        content = skill_md.read_text().lower()

        # Check for conflicting instructions
        conflict_patterns = {
            "command_override": {
                "patterns": [r'/\w+', r'slash command'],
                "severity": "HIGH",
                "description": "Skill may override SuperClaude commands"
            },
            "persona_conflict": {
                "patterns": [r'persona', r'you are', r'act as', r'role:'],
                "severity": "MEDIUM",
                "description": "Skill may conflict with Persona system"
            },
            "flag_conflict": {
                "patterns": [r'--\w+', r'flag:', r'option:'],
                "severity": "LOW",
                "description": "Skill mentions flags - check compatibility"
            },
            "mcp_overlap": {
                "patterns": [r'context7', r'sequential', r'magic', r'playwright'],
                "severity": "MEDIUM",
                "description": "Skill may overlap with MCP server functionality"
            },
            "todo_system": {
                "patterns": [r'todowrite', r'create todo', r'task list'],
                "severity": "LOW",
                "description": "Skill may interfere with TodoWrite system"
            },
            "quality_gates": {
                "patterns": [r'validation', r'quality check', r'lint'],
                "severity": "LOW",
                "description": "Skill may duplicate ORCHESTRATOR quality gates"
            }
        }

        for conflict_type, config in conflict_patterns.items():
            matches = []
            for pattern in config["patterns"]:
                if re.search(pattern, content):
                    matches.append(pattern)

            if matches:
                conflict = {
                    "type": conflict_type,
                    "severity": config["severity"],
                    "description": config["description"],
                    "matched_patterns": matches
                }
                conflicts_found.append(conflict)

                # Print result
                severity_icon = {
                    "HIGH": "🔴",
                    "MEDIUM": "🟡",
                    "LOW": "🟢"
                }
                print(f"  {severity_icon[config['severity']]} {config['severity']}: {config['description']}")
                print(f"     Patterns: {', '.join(matches)}")

        if not conflicts_found:
            print("  ✅ No conflicts detected")

        print()
        self.results["conflicts"] = conflicts_found

    def calculate_integration_score(self):
        """Calculate overall integration readiness score (0-100)"""
        score = 100

        # Token penalty
        token_total = self.results["token_analysis"]["total"]
        if token_total > 40000:
            score -= 30
        elif token_total > 20000:
            score -= 15
        elif token_total > 10000:
            score -= 5

        # Conflict penalty
        for conflict in self.results["conflicts"]:
            if conflict["severity"] == "HIGH":
                score -= 20
            elif conflict["severity"] == "MEDIUM":
                score -= 10
            elif conflict["severity"] == "LOW":
                score -= 3

        # Structure bonus
        if (self.skill_path / "references").exists():
            score += 5  # Good organization
        if (self.skill_path / "scripts").exists():
            score += 5  # Executable resources

        self.results["integration_score"] = max(0, min(100, score))

    def generate_recommendations(self):
        """Generate actionable recommendations"""
        print("💡 Recommendations:")
        print("-" * 50)

        recommendations = []

        # Token recommendations
        token_total = self.results["token_analysis"]["total"]
        if token_total > 20000:
            recommendations.append({
                "priority": "HIGH",
                "category": "Token Optimization",
                "action": "Consider splitting skill into smaller modules",
                "impact": f"Reduce from ~{token_total:,} to <20,000 tokens"
            })
            recommendations.append({
                "priority": "HIGH",
                "category": "Token Optimization",
                "action": "Move detailed content to references/ folder",
                "impact": "Load only when needed, save context"
            })
            recommendations.append({
                "priority": "MEDIUM",
                "category": "Token Optimization",
                "action": "Enable --uc compression by default",
                "impact": "30-50% token reduction"
            })

        # Conflict recommendations
        high_conflicts = [c for c in self.results["conflicts"] if c["severity"] == "HIGH"]
        if high_conflicts:
            for conflict in high_conflicts:
                recommendations.append({
                    "priority": "CRITICAL",
                    "category": "Conflict Resolution",
                    "action": f"Resolve {conflict['type']} conflict",
                    "impact": conflict["description"]
                })

        # Integration recommendations
        score = self.results["integration_score"]
        if score < 60:
            recommendations.append({
                "priority": "HIGH",
                "category": "Integration",
                "action": "Review skill design before integration",
                "impact": f"Current score: {score}/100"
            })

        # Add auto-activation recommendation
        if score >= 70:
            recommendations.append({
                "priority": "MEDIUM",
                "category": "Enhancement",
                "action": "Add skill to auto-activation matrix",
                "impact": "Enable automatic loading based on context"
            })

        # Print recommendations
        for rec in recommendations:
            priority_icon = {
                "CRITICAL": "🔴",
                "HIGH": "🟡",
                "MEDIUM": "🔵",
                "LOW": "🟢"
            }
            print(f"\n  {priority_icon[rec['priority']]} {rec['priority']}: {rec['category']}")
            print(f"     Action: {rec['action']}")
            print(f"     Impact: {rec['impact']}")

        if not recommendations:
            print("  ✅ Skill is well-optimized for integration")

        print()
        self.results["recommendations"] = recommendations

    def print_summary(self):
        """Print final summary"""
        print("\n" + "=" * 50)
        print("📋 SUMMARY")
        print("=" * 50)

        score = self.results["integration_score"]
        token_total = self.results["token_analysis"]["total"]
        conflicts_count = len(self.results["conflicts"])

        print(f"\nSkill: {self.results['skill_name']}")
        print(f"Integration Score: {score}/100", end=" ")

        if score >= 80:
            print("✅ EXCELLENT")
        elif score >= 60:
            print("⚡ GOOD")
        elif score >= 40:
            print("⚠️  NEEDS WORK")
        else:
            print("🔴 MAJOR ISSUES")

        print(f"Token Impact: ~{token_total:,} tokens ({(token_total/200000)*100:.1f}% of context)")
        print(f"Conflicts Found: {conflicts_count}")

        # Final recommendation
        print("\n" + "-" * 50)
        if score >= 70 and token_total < 20000:
            print("✅ Ready for integration with SuperClaude framework")
        elif score >= 50:
            print("⚡ Minor adjustments recommended before integration")
        else:
            print("🔴 Significant changes required before integration")

        print()

    def export_json(self, output_path: Optional[Path] = None):
        """Export results to JSON"""
        if output_path is None:
            output_path = self.skill_path / "integration_analysis.json"

        with open(output_path, 'w') as f:
            json.dump(self.results, f, indent=2)

        print(f"📁 Analysis exported to: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_skill_integration.py <skill-path> [--framework-path <path>]")
        print("\nExamples:")
        print("  python analyze_skill_integration.py ../pdf")
        print("  python analyze_skill_integration.py ../pdf --framework-path ~/.claude")
        print("  python analyze_skill_integration.py ../mcp-builder --framework-path ~/.claude")
        sys.exit(1)

    skill_path = sys.argv[1]
    framework_path = None

    # Parse optional framework path
    if "--framework-path" in sys.argv:
        idx = sys.argv.index("--framework-path")
        if idx + 1 < len(sys.argv):
            framework_path = sys.argv[idx + 1]

    # Run analysis
    analyzer = SkillAnalyzer(skill_path, framework_path)
    analyzer.analyze()
    analyzer.print_summary()

    # Export results
    analyzer.export_json()


if __name__ == "__main__":
    main()
