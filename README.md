# 🦸‍♂️ My Avengers: 1인 스타트업 자동화 팀 (Project FreeFlow)

> **"야근은 엑셀에게, 퇴근은 당신에게."**
> AI 에이전트 팀과 함께 운영되는 1인 기업 자동화 프로젝트 저장소입니다.

[![Website](https://img.shields.io/badge/Website-Live-green?style=for-the-badge&logo=github)](https://foolpoet44.github.io/my_avengers/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

## 🚀 Project Overview
이 프로젝트는 **1인 기업(Solo-preneur)**이 거대한 팀처럼 움직일 수 있도록 돕는 **'AI 참모 조직(My Avengers)'**을 구축하고, 그 결과물로 **'AX(AI Transformation) 교육 및 도구'**를 판매하는 비즈니스 실험입니다.

- **Brand Name**: FreeFlow (프리플로우)
- **Mission**: Work Less, Create More.
- **Product**: 현장 엔지니어를 위한 3시간 완성 자동화 밀키트 (AX Snack Bar)

## 👥 The Avengers (AI Agents)
DK님을 보좌하는 5명의 AI 요원들입니다.

| 요원 (Agent) | 역할 (Role) | 주요 임무 |
| :--- | :--- | :--- |
| **🛡️ Captain Organizer** | **PM / 전략** | 프로젝트 총괄, 일정 관리, 의사결정 지원 |
| **🦾 Tech Artificer** | **CTO / 개발** | 자동화 스크립트(Python) 개발, 웹사이트 구축 |
| **🔮 Creative Muse** | **CMO / 디자인** | 브랜딩, 카피라이팅, 디자인 디렉팅 |
| **👁️ Insight Architect** | **Analyst / 분석** | 시장/HR 트렌드 분석, 비즈니스 모델 설계 |
| **🕸️ System Guardian** | **COO / 운영** | 파일 구조 정리, 보안 및 백업 관리 |

## 🛠️ Developed Tools (AX Milky Kits)
실무에서 바로 사용할 수 있도록 개발된 파이썬 자동화 도구들입니다. (`tools/` 폴더 확인)

### 1. 🍱 엑셀 병합기 (Excel Merger)
- **파일**: `tools/excel_merger_kit.py`
- **기능**: 폴더 내 흩어진 수십 개의 엑셀 파일을 1초 만에 하나로 병합.
- **특징**: 무한 루프 방지, 원본 파일명 자동 태깅.
- **[Colab 버전]**: `Make_Excel_Merger.ipynb` (설치 없이 실행 가능)

### 2. 📰 뉴스 자동 수집기 (News Crawler)
- **파일**: `tools/news_crawler_kit.py`
- **기능**: 특정 키워드(예: "HR 트렌드")에 대한 최신 기사를 긁어서 CSV로 저장.
- **특징**: `requests`만 사용하여 가볍고 빠름. (엑셀 호환 CSV 저장)

### 3. 🧠 옵시디언 지식 검색기 (Obsidian Agent)
- **파일**: `tools/obsidian_agent.py`
- **기능**: 내 로컬 드라이브의 옵시디언 노트(Markdown)를 검색하여 문맥을 찾아줌.
- **특징**: `grep` 기반 초고속 검색 지원.

## 📂 Repository Structure
```
my_avengers/
├── README.md               # Project Introduction (This File)
├── index.html              # Landing Page (Product Website)
├── insight_architect.yaml  # Agent Persona Definition
├── ... (other agents)
├── tools/                  # Python Automation Scripts
│   ├── excel_merger_kit.py
│   ├── news_crawler_kit.py
│   └── obsidian_agent.py
└── docs/                   # Planning & Strategy Documents
    ├── BRAND_GUIDELINES.md
    ├── BUSINESS_MODEL_DRAFT.md
    ├── AX_SNACK_BAR_SYLLABUS.md
    └── ...
```

## 🔗 Links
- **Live Website**: [https://foolpoet44.github.io/my_avengers/](https://foolpoet44.github.io/my_avengers/)
- **GitHub Repo**: [https://github.com/foolpoet44/my_avengers](https://github.com/foolpoet44/my_avengers)

---
© 2026 FreeFlow. All rights reserved. One Logic, Infinite Possibilities.
