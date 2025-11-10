# Claude Code Skills - 빠른 참조 치트시트

## 🚀 설치

```bash
bash install-claude-skills.sh
```

## 📊 통계

- **총 Skills:** 49개
- **설치 위치:** `~/.claude/skills/`
- **자동 활성화:** 관련 요청 시

---

## 🎯 주요 Skills 빠른 참조

### 웹 개발
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `artifacts-builder` | React, dashboard, artifact | React + Tailwind + shadcn/ui 앱 |
| `senior-frontend` | frontend, optimization | 프론트엔드 최적화 |
| `senior-backend` | backend, API | 백엔드 개발 |
| `senior-fullstack` | fullstack | 풀스택 개발 |
| `webapp-testing` | test, Playwright | 웹앱 테스팅 |
| `mcp-builder` | MCP, integration | MCP 서버 생성 |

### UI/UX 디자인
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `ui-design-system` | design system, tokens | 디자인 시스템 구축 |
| `ux-researcher-designer` | persona, journey map | UX 리서치 |
| `canvas-design` | poster, visual art | 비주얼 디자인 |
| `theme-factory` | theme, styling | 테마 적용 |

### 아키텍처 & 인프라
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `senior-architect` | architecture, design | 시스템 아키텍처 |
| `senior-devops` | DevOps, CI/CD | 인프라 자동화 |
| `senior-security` | security, vulnerability | 보안 분석 |

### 데이터 & AI
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `senior-data-engineer` | data pipeline, ETL | 데이터 엔지니어링 |
| `senior-ml-engineer` | ML, model | ML 엔지니어링 |
| `senior-data-scientist` | analysis, prediction | 데이터 과학 |
| `senior-computer-vision` | computer vision, image | 컴퓨터 비전 |
| `senior-prompt-engineer` | prompt, LLM | 프롬프트 엔지니어링 |

### 코드 품질
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `code-reviewer` | review, quality | 코드 리뷰 |
| `test-driven-development` | TDD, test first | TDD 방법론 |
| `systematic-debugging` | debug, bug | 체계적 디버깅 |

### 문서 생성
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `xlsx` | Excel, spreadsheet | 스프레드시트 |
| `pdf` | PDF, document | PDF 문서 |
| `pptx` | PowerPoint, slides | 프레젠테이션 |
| `docx` | Word, document | Word 문서 |

### 재무 분석
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `analyzing-financial-statements` | financial ratios, P/E | 재무 비율 분석 |
| `creating-financial-models` | DCF, valuation | 재무 모델링 |

### 워크플로우
| Skill | 키워드 | 용도 |
|-------|--------|------|
| `executing-plans` | execute, implement | 계획 실행 |
| `writing-plans` | plan, planning | 계획 작성 |
| `subagent-driven-development` | subagent, parallel | 서브에이전트 개발 |
| `using-git-worktrees` | worktree, branches | Git worktrees |

---

## 💡 사용 예시 템플릿

### 웹앱 개발
```
"React + Tailwind CSS로 대시보드를 만들고,
 디자인 시스템을 적용하고, E2E 테스트를 작성해줘"
```
→ artifacts-builder + ui-design-system + webapp-testing

### UX 디자인
```
"사용자 페르소나를 만들고, 여정 맵을 그리고,
 프로토타입을 디자인해줘"
```
→ ux-researcher-designer + canvas-design

### 풀스택 + 보안
```
"보안을 고려한 API를 만들고, React 앱을 구축하고,
 CI/CD를 설정해줘"
```
→ senior-backend + senior-frontend + senior-security + senior-devops

### 데이터 파이프라인
```
"데이터 파이프라인을 구축하고, ML 모델을 훈련시키고,
 배포해줘"
```
→ senior-data-engineer + senior-ml-engineer + senior-devops

### 재무 분석
```
"재무제표를 분석하고, DCF 모델을 만들고,
 Excel과 PowerPoint로 보고서를 만들어줘"
```
→ analyzing-financial-statements + creating-financial-models + xlsx + pptx

---

## 🔧 문제 해결

### Skill 확인
```bash
ls ~/.claude/skills/
```

### 특정 Skill 재설치
```bash
rm -rf ~/.claude/skills/[skill-name]
bash install-claude-skills.sh
```

### 전체 재설치
```bash
rm -rf ~/.claude/skills/*
bash install-claude-skills.sh
```

---

## 📱 빠른 명령어

### 디자인 토큰 생성
```bash
python ~/.claude/skills/ui-design-system/scripts/design_token_generator.py "#3B82F6" modern json
```

### 페르소나 생성
```bash
python ~/.claude/skills/ux-researcher-designer/scripts/persona_generator.py user_data.json
```

### 컴포넌트 생성
```bash
python ~/.claude/skills/senior-frontend/scripts/component_generator.py ./src
```

### 재무 비율 계산
```bash
python ~/.claude/skills/analyzing-financial-statements/scripts/calculate_ratios.py financial_data.csv
```

---

## 📚 추가 정보

- **상세 가이드:** `~/.claude/skills/SKILLS_GUIDE.md`
- **설치 스크립트:** `install-claude-skills.sh`
- **공식 문서:** https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview

---

**업데이트:** 2025-01-10 | **버전:** 1.0 | **Skills:** 49개
