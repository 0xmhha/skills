# Skills 자동 활성화 시스템 (Auto-Activation)

SuperClaude 프레임워크와 Skills 시스템을 통합하여 대화 중 자동으로 적절한 스킬이 개입되도록 하는 시스템입니다.

## 개요

**목표:** 사용자가 명시적으로 스킬을 호출하지 않아도, 대화 내용과 컨텍스트를 분석하여 자동으로 필요한 스킬을 활성화합니다.

**통합 레이어:**
```yaml
User Request
    ↓
SuperClaude Orchestrator (Detection Engine)
    ↓
Skill Auto-Activation Decision
    ↓
Skill Loading → Task Execution
```

---

## 자동 활성화 로직

### Detection Rules

```python
# ~/.claude/SKILL_ORCHESTRATOR.md 에 추가

## Skill Auto-Activation Matrix

### File Extension Detection
| Extension | Skill | Confidence | Auto-Load |
|-----------|-------|------------|-----------|
| *.pdf | pdf | 95% | Yes |
| *.docx, *.doc | docx | 95% | Yes |
| *.xlsx, *.xls | xlsx | 95% | Yes |
| *.pptx, *.ppt | pptx | 95% | Yes |

### Keyword Detection
| Keywords | Skill | Confidence | Context |
|----------|-------|------------|---------|
| "pdf", "extract", "merge", "form" | pdf | 90% | 파일 처리 문맥 |
| "excel", "spreadsheet", "formula" | xlsx | 90% | 데이터 분석 문맥 |
| "powerpoint", "slides", "presentation" | pptx | 85% | 프레젠테이션 문맥 |
| "mcp server", "model context protocol" | mcp-builder | 92% | 개발 문맥 |
| "e2e test", "playwright", "web testing" | webapp-testing | 88% | 테스팅 문맥 |

### Combined Detection (File + Task)
| Pattern | Skill | Confidence |
|---------|-------|------------|
| *.pdf + "fill form" | pdf | 98% |
| *.xlsx + "pivot table" | xlsx | 97% |
| "create slides" + theme | pptx + theme-factory | 95% |
| "brand colors" + artifact | artifacts-builder + brand-guidelines | 93% |

### Multi-Skill Scenarios
| Scenario | Skills | Load Order |
|----------|--------|------------|
| "Extract PDF data to Excel" | pdf → xlsx | Sequential |
| "Create branded presentation" | theme-factory → brand-guidelines → pptx | Sequential |
| "Build MCP server and test" | mcp-builder → webapp-testing | Sequential |

---

## Implementation Strategy

### Phase 1: Detection Layer (ORCHESTRATOR.md 확장)

**추가할 섹션:**

```yaml
# 🎯 Skill Auto-Activation Engine

## Detection Process

### Step 1: Context Analysis
1. **File Analysis:**
   - Scan user message for file paths
   - Extract file extensions
   - Check file existence in working directory

2. **Keyword Matching:**
   - Match against skill keyword database
   - Calculate confidence score (0-100%)
   - Consider conversation context (last 3 messages)

3. **Task Pattern Recognition:**
   - Identify task type (create, extract, analyze, transform)
   - Match task patterns to skill capabilities
   - Factor in domain context

### Step 2: Skill Selection

**Decision Algorithm:**
```
if confidence_score >= 95%:
    → Auto-load skill (silent)
elif confidence_score >= 80%:
    → Suggest skill to user
    → "I notice you're working with PDF files. Should I use the PDF skill?"
elif confidence_score >= 60%:
    → Mention availability
    → "FYI: The PDF skill is available if you need it."
else:
    → No action
```

### Step 3: Skill Loading

**Progressive Loading:**
1. **Metadata Only** (always)
2. **SKILL.md Body** (when confidence >= 80%)
3. **References/Scripts** (on-demand during execution)

**Token Management:**
- Reserve 20% context for skill content
- Use --uc compression if context > 75%
- Unload skills after task completion

---

## Detection Rules Configuration

### ~/.claude/SKILLS_AUTO_CONFIG.yaml

```yaml
# Skills Auto-Activation Configuration

auto_activation:
  enabled: true
  confidence_threshold: 80  # Auto-load at 80%+
  suggestion_threshold: 60  # Suggest at 60%+
  silent_mode: false  # Notify user when auto-loading

skills:
  # Document Skills
  pdf:
    patterns:
      files: ["*.pdf"]
      keywords: ["pdf", "extract", "merge", "split", "form", "fillable"]
      tasks: ["extract_text", "merge_documents", "fill_form"]
    confidence_boost:
      file_present: +20
      task_match: +15
      keyword_match: +10

  docx:
    patterns:
      files: ["*.docx", "*.doc"]
      keywords: ["word", "document", "docx", "track changes"]
      tasks: ["edit_document", "extract_text", "format"]
    confidence_boost:
      file_present: +20
      task_match: +15

  xlsx:
    patterns:
      files: ["*.xlsx", "*.xls", "*.csv"]
      keywords: ["excel", "spreadsheet", "formula", "pivot", "chart"]
      tasks: ["data_analysis", "create_chart", "calculate"]
    confidence_boost:
      file_present: +20
      task_match: +15

  pptx:
    patterns:
      files: ["*.pptx", "*.ppt"]
      keywords: ["powerpoint", "slides", "presentation", "deck"]
      tasks: ["create_slides", "edit_presentation"]
    confidence_boost:
      file_present: +20
      task_match: +15

  # Technical Skills
  mcp-builder:
    patterns:
      keywords: ["mcp server", "model context protocol", "mcp tool"]
      tasks: ["create_mcp_server", "build_tool"]
    confidence_boost:
      keyword_match: +25
      framework_mention: +15

  webapp-testing:
    patterns:
      keywords: ["e2e test", "playwright", "web test", "browser automation"]
      tasks: ["test_webapp", "automate_browser"]
    confidence_boost:
      testing_context: +20

  # Creative Skills
  theme-factory:
    patterns:
      keywords: ["theme", "color scheme", "styling", "design system"]
      tasks: ["apply_theme", "create_theme"]
    dependencies: ["artifacts-builder"]  # Often used together

  brand-guidelines:
    patterns:
      keywords: ["brand", "logo", "color palette", "typography"]
      tasks: ["apply_branding"]
    dependencies: ["artifacts-builder", "theme-factory"]

# Conflict Resolution
conflicts:
  - skills: ["theme-factory", "brand-guidelines"]
    resolution: "Load both - complementary"
    order: ["brand-guidelines", "theme-factory"]

  - skills: ["pdf", "docx"]
    resolution: "User confirmation required"
    reason: "Ambiguous document type"

# Performance Settings
performance:
  max_concurrent_skills: 3
  token_reserve_per_skill: 5000  # Reserve 5K tokens per skill
  auto_unload_after: 300  # Unload after 5 minutes of inactivity
  cache_skills: true  # Cache recently used skills
```

---

## Integration with ORCHESTRATOR.md

### Add to Detection Engine Section:

```yaml
## 🔌 Skill Integration Layer

### Skill Detection Pipeline
1. **Pre-Analysis** (before routing)
   - Scan for file paths → Extract extensions
   - Extract keywords → Match skill patterns
   - Analyze task intent → Calculate confidence

2. **Skill Scoring**
   ```python
   base_confidence = 0

   # File extension match
   if file_extension in skill.patterns.files:
       base_confidence += 40

   # Keyword match
   matched_keywords = len(keywords ∩ skill.patterns.keywords)
   base_confidence += min(matched_keywords * 10, 30)

   # Task pattern match
   if task_type in skill.patterns.tasks:
       base_confidence += 20

   # Context boost
   if recent_conversation_mentions_skill:
       base_confidence += 10

   final_confidence = min(base_confidence, 100)
   ```

3. **Auto-Activation Decision**
   ```yaml
   if final_confidence >= auto_activation.confidence_threshold:
       - Load skill silently (if silent_mode)
       - Or notify user: "🔧 Auto-loading {skill_name} skill"
       - Add to active_skills list
       - Reserve token budget
   ```

4. **Token Budget Management**
   ```yaml
   available_tokens = 200000
   framework_usage = 15000  # SuperClaude base
   reserved_tokens = 20000  # Safety margin

   per_skill_budget = (available_tokens - framework_usage - reserved_tokens) / max_concurrent_skills

   if estimated_skill_tokens > per_skill_budget:
       - Enable --uc compression
       - Load only essential sections
       - Defer references to on-demand
   ```

### Routing Intelligence Update:

```yaml
# Add to Master Routing Table

| Pattern | Auto-Skill | Persona | MCP | Confidence |
|---------|------------|---------|-----|------------|
| "*.pdf + extract" | pdf | analyzer | Sequential | 98% |
| "*.xlsx + analyze data" | xlsx | analyzer | Sequential | 97% |
| "create slides + theme" | pptx + theme-factory | frontend | Magic | 95% |
| "build mcp server" | mcp-builder | architect | Context7 | 92% |
| "test web app" | webapp-testing | qa | Playwright | 90% |
| "branded document" | brand-guidelines | scribe | Context7 | 88% |
```
```

---

## User Experience Examples

### Example 1: PDF Processing (Silent Auto-Activation)
```
User: "이 report.pdf 파일에서 표를 추출해줘"

Claude (Internal):
  → File detected: report.pdf
  → Skill match: pdf (confidence: 95%)
  → Auto-loading pdf skill...
  → Task: extract_tables

Claude (To User):
  "report.pdf에서 표를 추출하겠습니다."
  [Uses pdf skill scripts/extract_tables.py]
  "총 3개의 표를 발견했습니다..."
```

### Example 2: Multi-Skill Scenario (Sequential)
```
User: "PDF 데이터를 Excel로 정리하고 차트 만들어줘"

Claude (Internal):
  → Pattern: PDF → Excel pipeline
  → Skills: pdf (98%) → xlsx (97%)
  → Auto-loading both skills...

Claude (To User):
  "PDF 데이터 추출 및 Excel 분석을 시작합니다."
  [Uses pdf skill → xlsx skill]
  "데이터를 추출하고 차트를 생성했습니다..."
```

### Example 3: Suggestion Mode (60-79% confidence)
```
User: "프레젠테이션 만들고 싶은데 디자인 도움이 필요해"

Claude (Internal):
  → Task: create_presentation
  → Skills: pptx (70%), theme-factory (65%)
  → Below auto-load threshold
  → Suggest to user

Claude (To User):
  "프레젠테이션 작성을 도와드리겠습니다.

   💡 Tip: PowerPoint 스킬과 테마 팩토리 스킬을 사용하면
   전문적인 디자인의 슬라이드를 빠르게 만들 수 있습니다.
   활성화할까요?"
```

---

## Monitoring & Analytics

### Skill Usage Tracking

```yaml
# ~/.claude/skills_analytics.json

{
  "session_id": "2025-10-31-001",
  "skills_activated": [
    {
      "skill": "pdf",
      "activation_type": "auto",
      "confidence": 95,
      "tokens_used": 4200,
      "execution_time": "2.3s",
      "success": true
    },
    {
      "skill": "xlsx",
      "activation_type": "manual",
      "tokens_used": 5100,
      "execution_time": "3.1s",
      "success": true
    }
  ],
  "total_tokens_saved": 12000,  # vs. always-loaded baseline
  "average_confidence": 92.5,
  "auto_activation_accuracy": 98.2  # % of auto-loads that were useful
}
```

---

## Testing & Validation

### Test Cases

```yaml
test_scenarios:
  - name: "PDF text extraction"
    input: "Extract text from document.pdf"
    expected_skill: "pdf"
    expected_confidence: 95

  - name: "Excel data analysis"
    input: "Analyze sales data in Q4_report.xlsx"
    expected_skill: "xlsx"
    expected_confidence: 97

  - name: "Ambiguous document"
    input: "Open this document and edit it"
    expected_behavior: "Ask for clarification"

  - name: "Multi-skill pipeline"
    input: "Convert PDF to Excel and create chart"
    expected_skills: ["pdf", "xlsx"]
    expected_order: ["pdf", "xlsx"]
```

---

## Implementation Checklist

- [ ] Create `~/.claude/SKILLS_AUTO_CONFIG.yaml`
- [ ] Extend `ORCHESTRATOR.md` with Skill Integration Layer
- [ ] Add detection rules to Detection Engine
- [ ] Implement confidence scoring algorithm
- [ ] Add skill loading/unloading logic
- [ ] Create user notification system
- [ ] Implement token budget management
- [ ] Add conflict resolution logic
- [ ] Create analytics tracking
- [ ] Test with all skill types
- [ ] Optimize performance (caching, lazy loading)
- [ ] Document user-facing behavior

---

## Benefits of Auto-Activation

✅ **User Experience**
- No need to remember skill names
- Natural conversation flow
- Automatic optimization

✅ **Token Efficiency**
- Load only when needed
- Unload after use
- Smart compression

✅ **Accuracy**
- High confidence detection (90%+)
- Multi-factor scoring
- Context-aware

✅ **Flexibility**
- Manual override always available
- Configurable thresholds
- Transparent operation

---

## Notes

**현재 상태:**
- Skills는 manual mention만 지원 ("Use the PDF skill...")
- 자동 활성화 기능 없음

**제안 구현:**
- SuperClaude Orchestrator 확장으로 자동 활성화 가능
- 설정 파일 기반 유연한 제어
- 토큰 효율성 및 UX 대폭 향상
