# 파일 정리 가이드

새로 추가된 파일들과 원본 파일들을 구분하고 정리하는 방법입니다.

## 📊 추가된 파일 목록

### ✅ 원래 있던 폴더에 추가된 파일

**skill-creator/scripts/** (폴더는 원래 있었음)
- `analyze_skill_integration.py` ← NEW (단일 스킬 분석 도구)
- `batch_analyze_skills.py` ← NEW (배치 분석 도구)
- `__pycache__/` ← NEW (Python 자동 생성 캐시 - 삭제 권장)

**원본 파일 (그대로 유지):**
- `init_skill.py`
- `package_skill.py`
- `quick_validate.py`

### 📄 새로 생성된 파일 (원래 없었음)

**루트 레벨:**
- `SKILL_AUTO_ACTIVATION.md` - 자동 활성화 시스템 가이드

**분석 결과 파일들:**
- `document-skills/pdf/integration_analysis.json`
- `document-skills/skills_dashboard.json`
- `mcp-builder/integration_analysis.json`

---

## 🗂️ 정리 옵션

### Option 1: 별도 폴더로 분리 (추천 ⭐)

새 파일들을 `_my_additions/` 폴더로 이동하여 원본과 완전히 분리:

```bash
# 자동 정리 스크립트 실행
./organize_new_files.sh
```

**결과 구조:**
```
skills/
├── _my_additions/              ← 새로 생성
│   ├── docs/
│   │   └── SKILL_AUTO_ACTIVATION.md
│   ├── tools/
│   │   ├── analyze_skill_integration.py
│   │   └── batch_analyze_skills.py
│   └── analysis_results/
│       ├── pdf_analysis.json
│       ├── document_skills_dashboard.json
│       └── mcp_builder_analysis.json
│
├── skill-creator/scripts/      ← 원본만 남음
│   ├── init_skill.py
│   ├── package_skill.py
│   └── quick_validate.py
```

**장점:**
- ✅ 원본과 완전 분리
- ✅ Git에서 무시하기 쉬움
- ✅ 삭제 시 한 번에 제거 가능

---

### Option 2: 네임스페이스로 구분

파일명에 접두사를 붙여 구분:

```bash
# skill-creator/scripts/ 안에서
mv analyze_skill_integration.py custom_analyze_skill_integration.py
mv batch_analyze_skills.py custom_batch_analyze_skills.py

# 루트 레벨
# SKILL_AUTO_ACTIVATION.md → CUSTOM_SKILL_AUTO_ACTIVATION.md
```

**장점:**
- ✅ 같은 폴더에서 관리
- ✅ 파일명만으로 구분 가능

**단점:**
- ⚠️ Git 히스토리에 섞임

---

### Option 3: Git으로 추적 관리

`.gitignore`에 추가하여 버전 관리에서 제외:

```bash
# .gitignore에 추가
echo "_my_additions/" >> .gitignore
echo "*/integration_analysis.json" >> .gitignore
echo "**/skills_dashboard.json" >> .gitignore
echo "**/__pycache__/" >> .gitignore
```

**장점:**
- ✅ 원본 저장소 깨끗하게 유지
- ✅ 필요 시 로컬에서만 사용

---

## 🚀 추천 실행 순서

### 1단계: Python 캐시 정리 (필수)
```bash
find . -type d -name "__pycache__" -exec rm -rf {} +
```

### 2단계: 파일 정리 (Option 1 추천)
```bash
# 별도 폴더로 이동
./organize_new_files.sh
```

### 3단계: Git 무시 설정
```bash
echo "_my_additions/" >> .gitignore
```

### 4단계: 도구 사용 시 경로 수정
```bash
# 이전
python3 skill-creator/scripts/analyze_skill_integration.py ...

# 이후 (Option 1 선택 시)
python3 _my_additions/tools/analyze_skill_integration.py ...
```

---

## 📋 파일별 용도 및 보관 여부

| 파일 | 용도 | 보관 필요? | 정리 방법 |
|------|------|-----------|----------|
| `SKILL_AUTO_ACTIVATION.md` | 자동 활성화 가이드 | ✅ Yes | docs/로 이동 |
| `analyze_skill_integration.py` | 단일 스킬 분석 | ✅ Yes | tools/로 이동 |
| `batch_analyze_skills.py` | 배치 분석 | ✅ Yes | tools/로 이동 |
| `*.json` (분석 결과) | 일회성 결과 | ⚠️ Optional | 삭제 또는 보관 |
| `__pycache__/` | Python 캐시 | ❌ No | 삭제 |

---

## 🧹 빠른 정리 명령어

### 최소한의 정리 (캐시만 삭제)
```bash
find . -type d -name "__pycache__" -exec rm -rf {} +
rm -f */integration_analysis.json
rm -f **/skills_dashboard.json
```

### 완전 정리 (모든 추가 파일 삭제)
```bash
# ⚠️ 주의: 추가한 모든 파일이 삭제됩니다!
git clean -fd
git checkout .
```

### 선택적 보관 (추천)
```bash
# 정리 스크립트 실행
./organize_new_files.sh

# .gitignore 업데이트
echo "_my_additions/" >> .gitignore
echo "**/__pycache__/" >> .gitignore
```

---

## 💾 백업 권장

정리 전 백업:
```bash
# 추가된 파일들 백업
tar -czf my_additions_backup_$(date +%Y%m%d).tar.gz \
  SKILL_AUTO_ACTIVATION.md \
  skill-creator/scripts/analyze_skill_integration.py \
  skill-creator/scripts/batch_analyze_skills.py \
  document-skills/pdf/integration_analysis.json \
  document-skills/skills_dashboard.json \
  mcp-builder/integration_analysis.json

echo "✅ Backup created: my_additions_backup_$(date +%Y%m%d).tar.gz"
```

---

## 🔄 나중에 복원하기

백업에서 복원:
```bash
tar -xzf my_additions_backup_YYYYMMDD.tar.gz
```

---

## ❓ 결정 가이드

**개발/분석 계속 사용할 예정:**
→ Option 1 (별도 폴더로 분리) 추천

**일회성 분석이었음:**
→ 백업 후 삭제

**원본 저장소에 기여 예정:**
→ Option 2 (네임스페이스) 또는 별도 브랜치

**깨끗한 원본 유지:**
→ .gitignore + 별도 폴더
