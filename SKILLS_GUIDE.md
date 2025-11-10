# Claude Code Skills - 종합 가이드

이 문서는 설치된 모든 Claude Code Skills의 역할과 사용방법을 정리한 종합 가이드입니다.

## 📚 목차

- [설치 방법](#설치-방법)
- [Skills 개요](#skills-개요)
- [카테고리별 Skills](#카테고리별-skills)
  - [개발 & 기술 (24개)](#개발--기술)
  - [UI/UX 디자인 (9개)](#uiux-디자인)
  - [문서 생성 (4개)](#문서-생성)
  - [재무 분석 (3개)](#재무-분석)
  - [워크플로우 & 베스트 프랙티스 (9개)](#워크플로우--베스트-프랙티스)
- [빠른 참조](#빠른-참조)
- [사용 예시](#사용-예시)

---

## 설치 방법

### 자동 설치 (권장)

```bash
# 설치 스크립트 다운로드 및 실행
curl -o install-claude-skills.sh https://raw.githubusercontent.com/YOUR_REPO/install-claude-skills.sh
chmod +x install-claude-skills.sh
./install-claude-skills.sh
```

또는 로컬에 저장된 스크립트 사용:

```bash
bash install-claude-skills.sh
```

### 수동 설치

```bash
# Skills 디렉토리 생성
mkdir -p ~/.claude/skills

# 저장소 클론
cd /tmp
git clone --depth 1 https://github.com/anthropics/skills.git
git clone --depth 1 https://github.com/anthropics/claude-cookbooks.git
git clone --depth 1 https://github.com/alirezarezvani/claude-skills.git
git clone --depth 1 https://github.com/obra/superpowers.git

# Skills 복사 (자세한 내용은 install-claude-skills.sh 참조)
```

### 설치 확인

```bash
# 설치된 Skills 개수 확인
ls -1 ~/.claude/skills | wc -l

# Skills 목록 확인
ls -1 ~/.claude/skills
```

---

## Skills 개요

**총 49개의 Skills 설치됨**

- 🔧 개발 & 기술: 24개
- 🎨 UI/UX 디자인: 9개
- 📄 문서 생성: 4개
- 💼 재무 분석: 3개
- 🔄 워크플로우 & 베스트 프랙티스: 9개

**Skills 작동 원리:**
- Skills는 요청과 관련된 경우 자동으로 활성화됩니다
- 필요할 때만 로드되어 성능에 영향을 주지 않습니다 (메타데이터만 ~30-50 토큰)
- 각 Skill은 전문 지식, 스크립트, 리소스를 포함합니다

---

## 카테고리별 Skills

## 개발 & 기술

### 웹 개발

#### `artifacts-builder`
**역할:** React + Tailwind CSS + shadcn/ui를 사용한 복잡한 HTML artifacts 빌드

**주요 기능:**
- React 18 + TypeScript + Vite 스택
- 40+ shadcn/ui 컴포넌트 사전 설치
- 단일 HTML 파일로 번들링
- 상태 관리 및 라우팅 지원

**사용 예시:**
```
"shadcn/ui를 사용해서 대시보드를 만들어줘"
"인터랙티브한 데이터 시각화 페이지를 만들어줘"
"복잡한 폼 시스템을 구축해줘"
```

**활성화 키워드:** artifact, React, dashboard, interactive, shadcn

---

#### `webapp-testing`
**역할:** Playwright를 사용한 로컬 웹 애플리케이션 테스팅

**주요 기능:**
- UI 검증 및 디버깅
- 크로스 브라우저 테스팅
- 스크린샷 비교
- 자동화된 E2E 테스트

**사용 예시:**
```
"localhost:3000의 로그인 폼을 테스트해줘"
"이 웹앱의 UI가 제대로 렌더링되는지 확인해줘"
"반응형 디자인을 여러 화면 크기에서 테스트해줘"
```

**활성화 키워드:** test, Playwright, UI verification, E2E

---

#### `mcp-builder`
**역할:** 고품질 MCP (Model Context Protocol) 서버 생성 가이드

**주요 기능:**
- 외부 API 및 서비스 통합
- MCP 서버 아키텍처 설계
- 베스트 프랙티스 제공

**사용 예시:**
```
"Notion API를 위한 MCP 서버를 만들어줘"
"커스텀 데이터베이스 연결 MCP 서버를 구축해줘"
```

**활성화 키워드:** MCP server, integration, API

---

### 시니어 엔지니어 전문가

#### `senior-frontend`
**역할:** React/Next.js/TypeScript/Tailwind CSS 프론트엔드 개발 전문가

**주요 기능:**
- 컴포넌트 자동 생성 (Component Generator)
- 번들 분석 및 최적화 (Bundle Analyzer)
- 프론트엔드 스캐폴딩
- 성능 최적화 및 베스트 프랙티스

**포함 스크립트:**
- `component_generator.py` - 컴포넌트 자동 생성
- `bundle_analyzer.py` - 번들 크기 분석 및 최적화
- `frontend_scaffolder.py` - 프론트엔드 프로젝트 구조 생성

**사용 예시:**
```
"Next.js 프로젝트를 최적화해줘"
"React 컴포넌트를 생성해줘"
"번들 크기를 분석하고 최적화해줘"
```

**활성화 키워드:** frontend, React, Next.js, component, optimization

---

#### `senior-backend`
**역할:** 백엔드 개발 및 서버 아키텍처 전문가

**주요 기능:**
- API 설계 및 구현
- 데이터베이스 스키마 설계
- 서버 최적화
- 보안 베스트 프랙티스

**사용 예시:**
```
"REST API를 설계해줘"
"데이터베이스 스키마를 최적화해줘"
"백엔드 성능을 개선해줘"
```

**활성화 키워드:** backend, API, database, server

---

#### `senior-fullstack`
**역할:** 풀스택 개발 전문가

**주요 기능:**
- 전체 스택 아키텍처 설계
- 프론트엔드-백엔드 통합
- 엔드-투-엔드 기능 구현

**사용 예시:**
```
"풀스택 애플리케이션을 구축해줘"
"프론트엔드와 백엔드를 연결해줘"
```

**활성화 키워드:** fullstack, full-stack, end-to-end

---

#### `senior-architect`
**역할:** 시스템 아키텍처 설계 전문가

**주요 기능:**
- 시스템 아키텍처 설계
- 확장성 및 유지보수성 고려
- 마이크로서비스 아키텍처
- 기술 스택 선정

**사용 예시:**
```
"확장 가능한 시스템 아키텍처를 설계해줘"
"마이크로서비스로 전환할 계획을 세워줘"
```

**활성화 키워드:** architecture, system design, scalability

---

#### `senior-devops`
**역할:** DevOps 및 인프라 자동화 전문가

**주요 기능:**
- CI/CD 파이프라인 구축
- 인프라 자동화
- 모니터링 및 로깅
- 컨테이너화 및 오케스트레이션

**사용 예시:**
```
"GitHub Actions CI/CD 파이프라인을 구축해줘"
"Docker 컨테이너화를 설정해줘"
"Kubernetes 배포 구성을 만들어줘"
```

**활성화 키워드:** DevOps, CI/CD, Docker, Kubernetes

---

#### `senior-security`
**역할:** 보안 전문가 및 취약점 분석

**주요 기능:**
- 보안 취약점 분석
- 코드 보안 리뷰
- 보안 베스트 프랙티스
- 침투 테스팅

**사용 예시:**
```
"이 코드의 보안 취약점을 분석해줘"
"OWASP Top 10 취약점을 검사해줘"
```

**활성화 키워드:** security, vulnerability, penetration test

---

#### `senior-secops`
**역할:** Security Operations 전문가

**주요 기능:**
- 보안 운영 자동화
- 위협 탐지 및 대응
- 보안 모니터링

**사용 예시:**
```
"보안 모니터링 시스템을 구축해줘"
"위협 탐지 규칙을 설정해줘"
```

**활성화 키워드:** SecOps, security operations, threat detection

---

#### `senior-qa`
**역할:** QA 및 테스팅 전문가

**주요 기능:**
- 테스트 전략 수립
- 자동화 테스트 구축
- 테스트 커버리지 분석
- 품질 보증 프로세스

**사용 예시:**
```
"테스트 전략을 수립해줘"
"자동화 테스트를 작성해줘"
"테스트 커버리지를 개선해줘"
```

**활성화 키워드:** QA, testing, test automation, quality

---

### 데이터 & AI 전문가

#### `senior-data-engineer`
**역할:** 데이터 엔지니어링 및 파이프라인 구축 전문가

**주요 기능:**
- 데이터 파이프라인 설계
- ETL/ELT 프로세스 구축
- 데이터 웨어하우스 아키텍처
- 데이터 품질 관리

**사용 예시:**
```
"데이터 파이프라인을 설계해줘"
"ETL 프로세스를 구축해줘"
```

**활성화 키워드:** data engineering, ETL, data pipeline

---

#### `senior-data-scientist`
**역할:** 데이터 분석 및 머신러닝 모델링 전문가

**주요 기능:**
- 데이터 분석 및 시각화
- 통계 모델링
- 예측 분석
- A/B 테스팅

**사용 예시:**
```
"이 데이터를 분석하고 인사이트를 제공해줘"
"예측 모델을 만들어줘"
```

**활성화 키워드:** data science, analysis, prediction

---

#### `senior-ml-engineer`
**역할:** 머신러닝 엔지니어링 전문가

**주요 기능:**
- ML 모델 훈련 및 배포
- MLOps 파이프라인
- 모델 최적화
- 프로덕션 ML 시스템

**사용 예시:**
```
"ML 모델을 프로덕션에 배포해줘"
"모델 성능을 최적화해줘"
```

**활성화 키워드:** machine learning, ML, model deployment

---

#### `senior-computer-vision`
**역할:** 컴퓨터 비전 전문가

**주요 기능:**
- 이미지 처리 및 분석
- 객체 탐지
- 이미지 분류
- 비전 모델 구축

**사용 예시:**
```
"이미지 분류 모델을 만들어줘"
"객체 탐지 시스템을 구축해줘"
```

**활성화 키워드:** computer vision, image processing, object detection

---

#### `senior-prompt-engineer`
**역할:** 프롬프트 엔지니어링 전문가

**주요 기능:**
- 효과적인 프롬프트 설계
- LLM 최적화
- Few-shot 학습
- 프롬프트 패턴 라이브러리

**사용 예시:**
```
"효과적인 프롬프트를 설계해줘"
"LLM 출력을 최적화해줘"
```

**활성화 키워드:** prompt engineering, LLM, AI prompts

---

### 코드 품질

#### `code-reviewer`
**역할:** 코드 리뷰 전문가

**주요 기능:**
- 코드 품질 분석
- 베스트 프랙티스 검증
- 버그 및 취약점 탐지
- 리팩토링 제안

**사용 예시:**
```
"이 코드를 리뷰해줘"
"코드 품질을 개선할 방법을 제안해줘"
```

**활성화 키워드:** code review, review, quality

---

#### `test-driven-development`
**역할:** TDD (Test-Driven Development) 방법론 전문가

**주요 기능:**
- 테스트 우선 작성
- Red-Green-Refactor 사이클
- 테스트 커버리지 보장

**핵심 원칙:**
1. 테스트를 먼저 작성
2. 테스트 실패 확인
3. 최소한의 코드로 통과시키기

**사용 예시:**
```
"TDD 방식으로 이 기능을 구현해줘"
"테스트를 먼저 작성해줘"
```

**활성화 키워드:** TDD, test-driven, write test first

---

#### `systematic-debugging`
**역할:** 체계적인 디버깅 전문가

**주요 기능:**
- 근본 원인 분석
- 단계별 디버깅 프로세스
- 재현 가능한 테스트 케이스

**사용 예시:**
```
"이 버그를 체계적으로 디버깅해줘"
"근본 원인을 찾아줘"
```

**활성화 키워드:** debug, debugging, bug fix

---

#### `requesting-code-review`
**역할:** 코드 리뷰 요청 준비 및 프로세스

**사용 예시:**
```
"코드 리뷰를 요청할 준비를 해줘"
```

**활성화 키워드:** request review, code review

---

#### `receiving-code-review`
**역할:** 코드 리뷰 피드백 수용 및 개선

**사용 예시:**
```
"리뷰 피드백을 반영해줘"
```

**활성화 키워드:** review feedback, code review

---

#### `testing-skills-with-subagents`
**역할:** 서브에이전트를 활용한 Skills 테스팅

**사용 예시:**
```
"이 Skill을 테스트해줘"
```

**활성화 키워드:** test skill, skill testing

---

### 워크플로우

#### `subagent-driven-development`
**역할:** 서브에이전트 기반 개발 방법론

**주요 기능:**
- 작업 분할 및 병렬 처리
- 서브에이전트 조정
- 효율적인 대규모 작업

**사용 예시:**
```
"서브에이전트를 사용해서 이 프로젝트를 개발해줘"
```

**활성화 키워드:** subagent, parallel development

---

#### `using-git-worktrees`
**역할:** Git worktrees 사용법 및 병렬 개발

**주요 기능:**
- 동시 브랜치 작업
- 격리된 작업 환경

**사용 예시:**
```
"Git worktree를 사용해서 병렬로 작업하고 싶어"
```

**활성화 키워드:** git worktree, parallel branches

---

## UI/UX 디자인

### `ui-design-system`
**역할:** UI 디자인 시스템 구축 전문가

**주요 기능:**
- 🎨 디자인 토큰 생성 (색상, 타이포그래피, 간격)
- 🧩 컴포넌트 시스템 아키텍처
- 📱 반응형 디자인 계산
- ♿ 접근성 준수 (WCAG)
- 🤝 개발자 핸드오프 문서

**포함 스크립트:**
- `design_token_generator.py` - 브랜드 컬러로부터 완전한 디자인 시스템 생성

**사용 예시:**
```
"브랜드 컬러 #3B82F6로 디자인 시스템을 만들어줘"
"디자인 토큰을 JSON/CSS/SCSS 형식으로 생성해줘"
"반응형 타이포그래피 스케일을 만들어줘"
"8pt 그리드 시스템을 설정해줘"
```

**출력 형식:** JSON, CSS, SCSS
**스타일:** modern, classic, playful

**활성화 키워드:** design system, design tokens, UI tokens

---

### `ux-researcher-designer`
**역할:** UX 리서치 및 디자인 전문가

**주요 기능:**
- 👥 데이터 기반 페르소나 생성
- 🗺️ 고객 여정 지도 작성
- 🧪 사용성 테스트 프레임워크
- 📊 리서치 분석 및 인사이트
- ✅ 디자인 검증 방법론

**포함 스크립트:**
- `persona_generator.py` - 사용자 데이터로부터 페르소나 생성
- `journey_mapper.py` - 고객 여정 맵 시각화

**사용 예시:**
```
"사용자 인터뷰 데이터로 페르소나를 만들어줘"
"고객 여정 맵을 작성해줘"
"사용성 테스트 계획을 수립해줘"
"UX 리서치 분석 보고서를 만들어줘"
```

**활성화 키워드:** UX research, persona, journey map, usability

---

### `canvas-design`
**역할:** 전문가 수준의 시각 디자인 아트 생성

**주요 기능:**
- 🎨 디자인 철학 기반 PNG/PDF 생성
- 🖼️ 뮤지엄 퀄리티 비주얼 아트
- 📐 다양한 디자인 철학 (미니멀리스트, 브루탈리스트, 모더니스트 등)
- 🎯 레이아웃, 타이포그래피, 컬러 전문

**디자인 철학 예시:**
- Concrete Poetry - 기념비적 형태와 대담한 기하학
- Chromatic Language - 색상을 주요 정보 시스템으로
- Analog Meditation - 조용한 시각적 명상
- Organic Systems - 자연적 클러스터링
- Geometric Silence - 순수한 질서와 절제

**사용 예시:**
```
"미니멀리스트 스타일의 포스터를 디자인해줘"
"브루탈리스트 철학으로 비주얼 아트를 만들어줘"
"기하학적이고 대담한 디자인을 만들어줘"
```

**활성화 키워드:** visual design, poster, art, design philosophy

---

### `theme-factory`
**역할:** 10가지 전문 테마로 artifacts 스타일링

**주요 기능:**
- 🎨 10개 사전 정의 전문 테마
- 🎭 커스텀 테마 즉석 생성
- 📊 슬라이드, 문서, HTML 랜딩페이지 적용
- 🌈 색상 팔레트 + 폰트 페어링

**사용 가능한 테마:**
1. Ocean Depths - 전문적이고 차분한 해양 테마
2. Sunset Boulevard - 따뜻하고 활기찬 석양 색상
3. Forest Canopy - 자연스럽고 안정적인 대지 톤
4. Modern Minimalist - 깔끔하고 현대적인 그레이스케일
5. Golden Hour - 풍부하고 따뜻한 가을 팔레트
6. Arctic Frost - 시원하고 선명한 겨울 테마
7. Desert Rose - 부드럽고 세련된 더스티 톤
8. Tech Innovation - 대담하고 현대적인 기술 미학
9. Botanical Garden - 신선하고 유기적인 정원 색상
10. Midnight Galaxy - 극적이고 우주적인 깊은 톤

**사용 예시:**
```
"이 프레젠테이션에 Ocean Depths 테마를 적용해줘"
"모던하고 미니멀한 테마를 만들어줘"
"커스텀 테마를 생성해줘"
```

**활성화 키워드:** theme, styling, color palette

---

### `algorithmic-art`
**역할:** p5.js를 사용한 생성 예술 창작

**주요 기능:**
- 시드 랜덤성을 사용한 생성 아트
- 플로우 필드 및 파티클 시스템
- 알고리즘 기반 비주얼

**사용 예시:**
```
"생성 예술 작품을 만들어줘"
"파티클 시스템으로 비주얼을 만들어줘"
```

**활성화 키워드:** generative art, p5.js, algorithmic art

---

### `slack-gif-creator`
**역할:** Slack 크기 제약에 최적화된 애니메이션 GIF 생성

**주요 기능:**
- Slack 업로드 제한 준수
- 최적화된 파일 크기
- 애니메이션 GIF 생성

**사용 예시:**
```
"Slack용 GIF를 만들어줘"
```

**활성화 키워드:** Slack GIF, animated GIF

---

### `brand-guidelines` (2종)
**역할:** 브랜드 아이덴티티 적용

**주요 기능:**
- Anthropic 공식 브랜드 컬러 및 타이포그래피 (공식)
- 기업 브랜드 가이드라인 적용 (커뮤니티)
- 일관된 브랜드 스타일 유지

**사용 예시:**
```
"Anthropic 브랜드 가이드라인을 적용해줘"
"브랜드 컬러로 이 디자인을 수정해줘"
```

**활성화 키워드:** brand, brand guidelines, branding

---

### `internal-comms`
**역할:** 내부 커뮤니케이션 작성 (보고서, 뉴스레터, FAQ)

**사용 예시:**
```
"내부 뉴스레터를 작성해줘"
"상태 보고서를 만들어줘"
```

**활성화 키워드:** internal communication, newsletter, status report

---

## 문서 생성

### `xlsx`
**역할:** Excel 스프레드시트 생성, 편집, 분석

**주요 기능:**
- 수식 및 함수 지원
- 차트 및 시각화
- 데이터 분석
- 포맷팅 및 스타일링

**사용 예시:**
```
"재무 보고서를 Excel로 만들어줘"
"피벗 테이블을 생성해줘"
"차트를 포함한 스프레드시트를 만들어줘"
```

**활성화 키워드:** Excel, spreadsheet, xlsx

---

### `pdf`
**역할:** PDF 문서 생성 및 조작

**주요 기능:**
- 텍스트 및 테이블 추출
- PDF 생성
- 문서 병합/분할
- 폼 처리

**사용 예시:**
```
"이 데이터를 PDF 보고서로 만들어줘"
"PDF에서 텍스트를 추출해줘"
"여러 PDF를 병합해줘"
```

**활성화 키워드:** PDF, document, extract

---

### `pptx`
**역할:** PowerPoint 프레젠테이션 생성 및 편집

**주요 기능:**
- 슬라이드 레이아웃 및 템플릿
- 차트 및 그래픽
- 자동 슬라이드 생성

**사용 예시:**
```
"프레젠테이션을 만들어줘"
"차트를 포함한 슬라이드를 생성해줘"
```

**활성화 키워드:** PowerPoint, presentation, slides, pptx

---

### `docx`
**역할:** Word 문서 생성 및 편집

**주요 기능:**
- 변경 사항 추적
- 주석 처리
- 포맷팅 보존
- 텍스트 추출

**사용 예시:**
```
"Word 문서를 생성해줘"
"이 데이터를 문서로 만들어줘"
```

**활성화 키워드:** Word, document, docx

---

## 재무 분석

### `analyzing-financial-statements`
**역할:** 재무제표 비율 계산 및 분석

**주요 기능:**
- 수익성 비율 (ROE, ROA, 이익률)
- 유동성 비율 (유동비율, 당좌비율)
- 레버리지 비율 (부채비율, 이자보상배수)
- 효율성 비율 (자산회전율, 재고회전율)
- 밸류에이션 비율 (P/E, P/B, EV/EBITDA)

**포함 스크립트:**
- `calculate_ratios.py` - 재무 비율 계산 엔진
- `interpret_ratios.py` - 비율 해석 및 벤치마킹

**사용 예시:**
```
"이 재무제표를 분석해줘"
"ROE와 ROA를 계산해줘"
"재무 비율을 업계 벤치마크와 비교해줘"
```

**활성화 키워드:** financial statement, financial ratios, ROE, P/E

---

### `creating-financial-models`
**역할:** 고급 재무 모델링 (DCF, 민감도 분석, 시뮬레이션)

**주요 기능:**
- DCF (현금흐름할인법) 분석
- 민감도 분석
- 몬테카를로 시뮬레이션
- 시나리오 플래닝
- WACC 계산

**포함 스크립트:**
- `dcf_model.py` - DCF 모델링
- `sensitivity_analysis.py` - 민감도 분석

**사용 예시:**
```
"DCF 밸류에이션 모델을 만들어줘"
"민감도 분석을 수행해줘"
"몬테카를로 시뮬레이션으로 리스크를 평가해줘"
```

**활성화 키워드:** DCF, valuation, financial model, Monte Carlo

---

### `applying-brand-guidelines` (재무용)
**역할:** 기업 브랜드 가이드라인을 재무 문서에 적용

**사용 예시:**
```
"이 재무 보고서에 브랜드 스타일을 적용해줘"
```

**활성화 키워드:** brand, financial branding

---

## 워크플로우 & 베스트 프랙티스

### `executing-plans`
**역할:** 계획 실행 프로세스

**사용 예시:**
```
"이 개발 계획을 실행해줘"
```

**활성화 키워드:** execute plan, implementation

---

### `writing-plans`
**역할:** 구조화된 계획 작성

**사용 예시:**
```
"프로젝트 계획을 작성해줘"
```

**활성화 키워드:** write plan, planning

---

### `finishing-a-development-branch`
**역할:** 개발 브랜치 마무리 프로세스

**사용 예시:**
```
"이 브랜치를 마무리하고 병합 준비를 해줘"
```

**활성화 키워드:** finish branch, merge preparation

---

### `verification-before-completion`
**역할:** 완료 전 검증 체크리스트

**사용 예시:**
```
"배포 전에 검증해줘"
```

**활성화 키워드:** verification, validation, pre-deployment

---

### `defense-in-depth`
**역할:** 심층 방어 보안 전략

**사용 예시:**
```
"다층 보안 전략을 구현해줘"
```

**활성화 키워드:** defense in depth, layered security

---

### `dispatching-parallel-agents`
**역할:** 병렬 에이전트 디스패칭 및 조정

**사용 예시:**
```
"여러 작업을 병렬로 처리해줘"
```

**활성화 키워드:** parallel agents, concurrent tasks

---

### `root-cause-tracing`
**역할:** 근본 원인 추적 및 분석

**사용 예시:**
```
"이 문제의 근본 원인을 찾아줘"
```

**활성화 키워드:** root cause, trace, analysis

---

### `writing-skills`
**역할:** 새로운 Skills 작성 가이드

**사용 예시:**
```
"새로운 Skill을 만들고 싶어"
```

**활성화 키워드:** create skill, write skill

---

### `skill-creator`
**역할:** Skill 생성 도구

**사용 예시:**
```
"Skill을 생성해줘"
```

**활성화 키워드:** skill creator, create skill

---

### `cookbook-audit`
**역할:** Anthropic Cookbook 노트북 감사

**주요 기능:**
- 노트북 품질 평가
- 베스트 프랙티스 검증
- 개선 사항 제안

**사용 예시:**
```
"이 Cookbook 노트북을 감사해줘"
```

**활성화 키워드:** cookbook audit, notebook review

---

## 빠른 참조

### 카테고리별 주요 Skills

| 카테고리 | 주요 Skills | 사용 시나리오 |
|---------|------------|--------------|
| **웹 개발** | `artifacts-builder`, `senior-frontend`, `webapp-testing` | React 앱 개발, UI 구축, 테스팅 |
| **UI/UX 디자인** | `ui-design-system`, `ux-researcher-designer`, `canvas-design` | 디자인 시스템, 페르소나, 비주얼 아트 |
| **백엔드** | `senior-backend`, `senior-devops`, `senior-architect` | API 개발, 인프라, 아키텍처 |
| **데이터 & AI** | `senior-data-engineer`, `senior-ml-engineer`, `senior-data-scientist` | 데이터 파이프라인, ML 모델 |
| **보안** | `senior-security`, `senior-secops`, `defense-in-depth` | 보안 분석, 취약점 검사 |
| **문서** | `xlsx`, `pdf`, `pptx`, `docx` | 스프레드시트, 프레젠테이션, 문서 |
| **재무** | `analyzing-financial-statements`, `creating-financial-models` | 재무 분석, DCF 모델링 |
| **코드 품질** | `code-reviewer`, `test-driven-development`, `systematic-debugging` | 코드 리뷰, TDD, 디버깅 |
| **워크플로우** | `executing-plans`, `writing-plans`, `subagent-driven-development` | 계획 수립 및 실행 |

---

## 사용 예시

### 시나리오 1: 웹 애플리케이션 개발

```
요청: "React와 Tailwind CSS를 사용해서 사용자 대시보드를 만들고,
      디자인 시스템을 구축하고, E2E 테스트를 작성해줘"

활성화되는 Skills:
1. artifacts-builder - React 대시보드 구축
2. ui-design-system - 디자인 시스템 생성
3. senior-frontend - 최적화 및 베스트 프랙티스
4. webapp-testing - Playwright E2E 테스트
5. test-driven-development - TDD 방식 적용
```

### 시나리오 2: UX 리서치 및 디자인

```
요청: "사용자 인터뷰 데이터를 분석하고 페르소나를 만든 다음,
      고객 여정 맵을 그리고, 프로토타입을 디자인해줘"

활성화되는 Skills:
1. ux-researcher-designer - 페르소나 생성 및 여정 맵
2. ui-design-system - 디자인 토큰 및 컴포넌트
3. canvas-design - 비주얼 프로토타입
4. theme-factory - 테마 적용
```

### 시나리오 3: 재무 분석 및 보고

```
요청: "이 기업의 재무제표를 분석하고, DCF 모델을 만들고,
      Excel 보고서와 PowerPoint 프레젠테이션을 생성해줘"

활성화되는 Skills:
1. analyzing-financial-statements - 재무 비율 분석
2. creating-financial-models - DCF 모델링
3. xlsx - Excel 보고서 생성
4. pptx - 프레젠테이션 생성
5. theme-factory - 전문 테마 적용
```

### 시나리오 4: 풀스택 개발 + 보안

```
요청: "보안을 고려한 REST API를 설계하고, React 프론트엔드를 구축하고,
      CI/CD 파이프라인을 설정하고, 보안 감사를 수행해줘"

활성화되는 Skills:
1. senior-backend - REST API 설계
2. senior-frontend - React 프론트엔드
3. senior-security - 보안 분석
4. senior-devops - CI/CD 파이프라인
5. code-reviewer - 코드 리뷰
6. defense-in-depth - 다층 보안
```

### 시나리오 5: 데이터 파이프라인 + ML

```
요청: "데이터 파이프라인을 구축하고, ML 모델을 훈련시키고,
      프로덕션에 배포하고, 모니터링을 설정해줘"

활성화되는 Skills:
1. senior-data-engineer - 데이터 파이프라인
2. senior-ml-engineer - ML 모델 훈련 및 배포
3. senior-devops - 인프라 및 모니터링
4. systematic-debugging - 디버깅
```

---

## 고급 사용 팁

### 1. 여러 Skills 조합하기

Skills는 자동으로 조합되어 복잡한 작업을 수행합니다:

```
"TDD 방식으로 React 컴포넌트를 만들고, 디자인 시스템을 적용하고,
 Playwright로 테스트하고, 코드 리뷰를 받고 싶어"
```

이 경우 다음 Skills가 순차적으로 활성화됩니다:
- `test-driven-development` → 테스트 먼저 작성
- `artifacts-builder` → React 컴포넌트 구현
- `ui-design-system` → 디자인 토큰 적용
- `webapp-testing` → Playwright 테스트
- `requesting-code-review` → 리뷰 준비
- `code-reviewer` → 코드 리뷰

### 2. 명시적 Skill 지정

필요한 경우 Skill을 명시적으로 지정할 수 있습니다:

```
"senior-frontend skill을 사용해서 이 프로젝트를 최적화해줘"
```

### 3. Skills 비활성화

특정 Skill을 사용하지 않으려면 명시적으로 요청:

```
"디자인 시스템 없이 간단한 HTML을 만들어줘"
```

---

## 문제 해결

### Skill이 활성화되지 않는 경우

1. **키워드 확인:** 관련 키워드를 명확히 언급했는지 확인
2. **명시적 요청:** Skill 이름을 직접 언급
3. **설치 확인:** `ls ~/.claude/skills/[skill-name]`으로 설치 확인

### Skill 재설치

```bash
# 특정 Skill 재설치
rm -rf ~/.claude/skills/[skill-name]
# 설치 스크립트 재실행
bash install-claude-skills.sh
```

### 전체 Skills 초기화

```bash
# 모든 Skills 삭제
rm -rf ~/.claude/skills/*

# 재설치
bash install-claude-skills.sh
```

---

## 추가 리소스

### 공식 문서
- [Claude Skills 공식 문서](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
- [Anthropic Skills GitHub](https://github.com/anthropics/skills)
- [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks)

### 커뮤니티 리소스
- [Community Skills](https://github.com/alirezarezvani/claude-skills)
- [Superpowers](https://github.com/obra/superpowers)
- [Awesome Claude Skills](https://github.com/travisvn/awesome-claude-skills)

### 지원
- [Claude Support](https://support.claude.com)
- [GitHub Issues](https://github.com/anthropics/skills/issues)

---

**마지막 업데이트:** 2025-01-10
**버전:** 1.0
**총 Skills:** 49개
