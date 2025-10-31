#!/bin/bash

# 새 파일들을 정리할 폴더 생성
mkdir -p _my_additions/{docs,tools,analysis_results}

echo "📦 Organizing new files..."

# 1. 문서를 docs로 이동
echo "  Moving documentation..."
mv SKILL_AUTO_ACTIVATION.md _my_additions/docs/

# 2. 분석 도구를 tools로 이동
echo "  Moving analysis tools..."
cp skill-creator/scripts/analyze_skill_integration.py _my_additions/tools/
cp skill-creator/scripts/batch_analyze_skills.py _my_additions/tools/

# 3. 분석 결과를 analysis_results로 이동
echo "  Moving analysis results..."
mv document-skills/pdf/integration_analysis.json _my_additions/analysis_results/pdf_analysis.json
mv document-skills/skills_dashboard.json _my_additions/analysis_results/document_skills_dashboard.json
mv mcp-builder/integration_analysis.json _my_additions/analysis_results/mcp_builder_analysis.json

# 4. Python 캐시 삭제
echo "  Cleaning Python cache..."
rm -rf skill-creator/scripts/__pycache__

echo "✅ Organization complete!"
echo ""
echo "📁 New structure:"
tree -L 2 _my_additions/

