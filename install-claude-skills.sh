#!/bin/bash

# Claude Code Skills Installation Script
# This script installs all curated Claude Code Skills from official and community sources

set -e

echo "🚀 Starting Claude Code Skills Installation..."
echo ""

# Create skills directory if it doesn't exist
SKILLS_DIR="$HOME/.claude/skills"
mkdir -p "$SKILLS_DIR"

# Create temporary directory for cloning
TMP_DIR="/tmp/claude-skills-install-$$"
mkdir -p "$TMP_DIR"
cd "$TMP_DIR"

echo "📦 Step 1/4: Cloning repositories..."
echo ""

# Clone official Anthropic skills
echo "  • Cloning official Anthropic skills..."
git clone --depth 1 https://github.com/anthropics/skills.git anthropic-skills 2>&1 | grep -v "^remote:" || true

# Clone official Anthropic cookbooks (financial skills)
echo "  • Cloning Anthropic cookbooks..."
git clone --depth 1 https://github.com/anthropics/claude-cookbooks.git 2>&1 | grep -v "^remote:" || true

# Clone community skills
echo "  • Cloning community skills..."
git clone --depth 1 https://github.com/alirezarezvani/claude-skills.git community-skills 2>&1 | grep -v "^remote:" || true

# Clone superpowers (development workflow skills)
echo "  • Cloning superpowers..."
git clone --depth 1 https://github.com/obra/superpowers.git 2>&1 | grep -v "^remote:" || true

echo ""
echo "✅ Repositories cloned successfully"
echo ""

echo "📂 Step 2/4: Installing official Anthropic skills..."
echo ""

# Install official Anthropic skills
cd "$TMP_DIR/anthropic-skills"
ANTHROPIC_SKILLS=(
  "artifacts-builder"
  "mcp-builder"
  "webapp-testing"
  "algorithmic-art"
  "canvas-design"
  "slack-gif-creator"
  "brand-guidelines"
  "internal-comms"
  "theme-factory"
  "skill-creator"
)

for skill in "${ANTHROPIC_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

# Install document skills
cd "$TMP_DIR/anthropic-skills/document-skills"
DOCUMENT_SKILLS=("xlsx" "pdf" "pptx" "docx")

for skill in "${DOCUMENT_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

echo ""
echo "📂 Step 3/4: Installing community skills..."
echo ""

# Install financial skills from cookbooks
cd "$TMP_DIR/claude-cookbooks/skills/custom_skills"
FINANCIAL_SKILLS=(
  "analyzing-financial-statements"
  "creating-financial-models"
  "applying-brand-guidelines"
)

for skill in "${FINANCIAL_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

# Install cookbook audit skill
if [ -d "$TMP_DIR/claude-cookbooks/.claude/skills/cookbook-audit" ]; then
  echo "  ✓ Installing cookbook-audit"
  cp -r "$TMP_DIR/claude-cookbooks/.claude/skills/cookbook-audit" "$SKILLS_DIR/"
fi

# Install engineering team skills
cd "$TMP_DIR/community-skills/engineering-team"
ENGINEERING_SKILLS=(
  "senior-frontend"
  "senior-backend"
  "senior-fullstack"
  "senior-devops"
  "senior-secops"
  "senior-security"
  "senior-architect"
  "senior-qa"
  "senior-data-engineer"
  "senior-data-scientist"
  "senior-ml-engineer"
  "senior-computer-vision"
  "senior-prompt-engineer"
  "code-reviewer"
)

for skill in "${ENGINEERING_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

# Install product team skills (UI/UX)
cd "$TMP_DIR/community-skills/product-team"
PRODUCT_SKILLS=(
  "ui-design-system"
  "ux-researcher-designer"
)

for skill in "${PRODUCT_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

echo ""
echo "📂 Step 4/4: Installing development workflow skills..."
echo ""

# Install superpowers workflow skills
cd "$TMP_DIR/superpowers/skills"
WORKFLOW_SKILLS=(
  "test-driven-development"
  "systematic-debugging"
  "requesting-code-review"
  "receiving-code-review"
  "finishing-a-development-branch"
  "using-git-worktrees"
  "executing-plans"
  "writing-plans"
  "subagent-driven-development"
  "dispatching-parallel-agents"
  "root-cause-tracing"
  "verification-before-completion"
  "writing-skills"
  "testing-skills-with-subagents"
  "defense-in-depth"
)

for skill in "${WORKFLOW_SKILLS[@]}"; do
  if [ -d "$skill" ]; then
    echo "  ✓ Installing $skill"
    cp -r "$skill" "$SKILLS_DIR/"
  fi
done

echo ""
echo "🧹 Cleaning up temporary files..."
cd "$HOME"
rm -rf "$TMP_DIR"

echo ""
echo "✅ Installation complete!"
echo ""
echo "📊 Summary:"
SKILL_COUNT=$(ls -1 "$SKILLS_DIR" | wc -l | tr -d ' ')
echo "  • Total skills installed: $SKILL_COUNT"
echo "  • Installation location: $SKILLS_DIR"
echo ""
echo "🎉 All Claude Code Skills have been successfully installed!"
echo ""
echo "💡 Usage:"
echo "  Skills are automatically activated when you make relevant requests to Claude Code."
echo "  For example:"
echo "    - 'Create a React dashboard' → activates artifacts-builder"
echo "    - 'Analyze this financial statement' → activates analyzing-financial-statements"
echo "    - 'Design a UI component' → activates ui-design-system"
echo ""
echo "📚 For detailed documentation, see: ~/.claude/skills/SKILLS_GUIDE.md"
echo "📋 For quick reference, see: ~/.claude/skills/SKILLS_CHEATSHEET.md"
echo ""
