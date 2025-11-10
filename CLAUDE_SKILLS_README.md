# Claude Code Skills 설치 및 사용 가이드

이 저장소에는 Claude Code에서 사용할 수 있는 49개의 전문 Skills 설치 스크립트와 문서가 포함되어 있습니다.

## 📦 포함 내용

- `install-claude-skills.sh` - 자동 설치 스크립트
- `~/.claude/skills/SKILLS_GUIDE.md` - 상세 사용 가이드
- `~/.claude/skills/SKILLS_CHEATSHEET.md` - 빠른 참조 치트시트

## 🚀 빠른 시작

### 1. 설치

```bash
# 이 저장소의 루트에서 실행
bash install-claude-skills.sh
```

설치가 완료되면 `~/.claude/skills/` 디렉토리에 49개의 Skills가 설치됩니다.

### 2. 설치 확인

```bash
# 설치된 Skills 개수 확인
ls -1 ~/.claude/skills | wc -l

# Skills 목록 확인
ls -1 ~/.claude/skills
```

### 3. 사용

Skills는 관련 요청을 하면 자동으로 활성화됩니다. 예:

```
"React + Tailwind CSS로 대시보드를 만들어줘"
→ artifacts-builder, senior-frontend 자동 활성화

"이 재무제표를 분석해줘"
→ analyzing-financial-statements 자동 활성화

"디자인 시스템을 만들어줘"
→ ui-design-system 자동 활성화
```

## 📚 설치되는 Skills (49개)

### 🔧 개발 & 기술 (24개)
- **웹 개발**: artifacts-builder, webapp-testing, mcp-builder
- **시니어 엔지니어**: senior-frontend, senior-backend, senior-fullstack, senior-architect, senior-devops, senior-security, senior-secops, senior-qa
- **데이터 & AI**: senior-data-engineer, senior-data-scientist, senior-ml-engineer, senior-computer-vision, senior-prompt-engineer
- **코드 품질**: code-reviewer, test-driven-development, systematic-debugging, requesting-code-review, receiving-code-review, testing-skills-with-subagents
- **워크플로우**: subagent-driven-development, using-git-worktrees

### 🎨 UI/UX 디자인 (9개)
- ui-design-system, ux-researcher-designer, canvas-design
- theme-factory, algorithmic-art, slack-gif-creator
- brand-guidelines (2종), internal-comms

### 📄 문서 생성 (4개)
- xlsx, pdf, pptx, docx

### 💼 재무 분석 (3개)
- analyzing-financial-statements
- creating-financial-models
- applying-brand-guidelines

### 🔄 워크플로우 & 베스트 프랙티스 (9개)
- executing-plans, writing-plans
- finishing-a-development-branch
- verification-before-completion
- defense-in-depth
- dispatching-parallel-agents
- root-cause-tracing
- writing-skills, skill-creator
- cookbook-audit

## 📖 상세 문서

### SKILLS_GUIDE.md
**위치**: `~/.claude/skills/SKILLS_GUIDE.md`

각 Skill의 상세 역할, 사용 방법, 활성화 키워드, 예시 코드를 포함한 종합 가이드입니다.

**내용:**
- 설치 방법
- Skills 개요
- 카테고리별 상세 설명
- 사용 예시
- 문제 해결

### SKILLS_CHEATSHEET.md
**위치**: `~/.claude/skills/SKILLS_CHEATSHEET.md`

빠른 참조를 위한 치트시트입니다.

**내용:**
- 주요 Skills 목록
- 활성화 키워드
- 빠른 사용 템플릿
- 명령어 참조

## 💡 주요 사용 시나리오

### 웹 애플리케이션 개발
```
"React와 Tailwind CSS를 사용해서 사용자 대시보드를 만들고,
 디자인 시스템을 구축하고, E2E 테스트를 작성해줘"
```
활성화: artifacts-builder, ui-design-system, webapp-testing, senior-frontend

### UX 디자인 프로젝트
```
"사용자 인터뷰 데이터를 분석하고 페르소나를 만든 다음,
 고객 여정 맵을 그리고, 프로토타입을 디자인해줘"
```
활성화: ux-researcher-designer, ui-design-system, canvas-design

### 풀스택 개발 + 보안
```
"보안을 고려한 REST API를 설계하고, React 프론트엔드를 구축하고,
 CI/CD 파이프라인을 설정하고, 보안 감사를 수행해줘"
```
활성화: senior-backend, senior-frontend, senior-security, senior-devops

### 재무 분석 및 보고
```
"이 기업의 재무제표를 분석하고, DCF 모델을 만들고,
 Excel 보고서와 PowerPoint 프레젠테이션을 생성해줘"
```
활성화: analyzing-financial-statements, creating-financial-models, xlsx, pptx

## 🔧 문제 해결

### Skill이 활성화되지 않는 경우
1. 관련 키워드를 명확히 언급
2. Skill 이름을 직접 언급
3. 설치 확인: `ls ~/.claude/skills/[skill-name]`

### 특정 Skill 재설치
```bash
rm -rf ~/.claude/skills/[skill-name]
bash install-claude-skills.sh
```

### 전체 Skills 초기화
```bash
rm -rf ~/.claude/skills/*
bash install-claude-skills.sh
```

## 📋 요구 사항

- **Git**: 저장소 클론을 위해 필요
- **Bash**: 스크립트 실행 환경
- **인터넷 연결**: 저장소 다운로드

## 🌐 출처

이 Skills는 다음 공식 및 커뮤니티 저장소에서 수집되었습니다:

- [Anthropic Skills](https://github.com/anthropics/skills) - 공식 Anthropic Skills
- [Anthropic Cookbooks](https://github.com/anthropics/claude-cookbooks) - 재무 분석 Skills
- [Community Skills](https://github.com/alirezarezvani/claude-skills) - 엔지니어링 팀 Skills
- [Superpowers](https://github.com/obra/superpowers) - 개발 워크플로우 Skills

## 📚 추가 리소스

- [Claude Skills 공식 문서](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
- [Claude Code 문서](https://code.claude.com/docs/overview)
- [Claude Support](https://support.claude.com)

## 📝 라이선스

각 Skill은 원본 저장소의 라이선스를 따릅니다. 자세한 내용은 각 Skill의 LICENSE 파일을 참조하세요.

## 🤝 기여

이 스크립트 및 문서에 대한 개선 사항이나 제안이 있으시면 이슈를 열어주세요.

---

**마지막 업데이트**: 2025-01-10
**버전**: 1.0
**총 Skills**: 49개
