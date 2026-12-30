# 근거 시트 — AI 롤플레잉 교육(영업·고객응대 연습)

- 대상 원고: `C:\job\project\malgnblog\articles\ai-roleplay-sales-service-training.md`
- 작성: 이채영(b-에듀테크) · 수집일 2026-12-30(KST) · 수집 방법: WebSearch + WebFetch(원문 페이지·Crossref 메타데이터)
- 규칙: 본문의 수치·연구 결과는 이 시트에 있는 것만 쓴다. 업체 마케팅 효과 수치는 수집하지 않았다. 특정 상용 제품·업체명은 쓰지 않는다.
- 이 시트는 **작성자 자체 수집**이다. 외부 검수자 재대조 전이다.

---

## S1. 시뮬레이션 기반 학습 메타분석 (고등교육)

- 출처: Chernikova, O., Heitzmann, N., Stadler, M., Holzberger, D., Seidel, T., & Fischer, F. (2020). Simulation-Based Learning in Higher Education: A Meta-Analysis. *Review of Educational Research*, 90(4), 499–541.
- 발행 주체: American Educational Research Association(SAGE) · 온라인 2020-06-15, 인쇄 2020-08
- URL: https://doi.org/10.3102/0034654320933544 (메타데이터 확인: https://api.crossref.org/works/10.3102/0034654320933544)
- 확인 내용(Crossref 초록):
  - 실증 연구 **145편** 메타분석, 전체 효과 **g = 0.85**(대형 효과). TUM 연구자 포털 요약에 SE 0.08, 95% CI [0.69, 1.02].
  - 기술 활용과 **스캐폴딩(학습 지원)** 모두 긍정 효과. 사전지식 높은 학습자는 성찰 단계에서, 낮은 학습자는 예시 지원에서 더 배움.
  - 의학·교사교육·경영 등 분야 전반에서 유지.
  - 인용(원문): "simulations are among the most effective means to facilitate learning of complex skills across domains."
- 사용 범위: "145편 전체 효과 g = 0.85" 그리고 **별도 결과로** "기술 활용·스캐폴딩도 각각 긍정 효과". g = 0.85를 스캐폴딩이 있을 때의 효과로, 또는 스캐폴딩 없으면 효과가 없다는 뜻으로 쓰지 않는다(q1 상-1). "도구만 열어 두지 말라"는 권고는 블로그팀 판단으로 분리해 표기한다. **대상이 고등교육**이며 AI 롤플레잉 연구가 아님을 본문에 밝힌다.
- 미확인: 원문 PDF(LMU 저장소) 접속 시간초과로 조절변인별 효과크기 미열람 → 본문에 쓰지 않는다.

## S2. Rehearsal — LLM 시뮬레이션으로 갈등 대처 연습 (CHI 2024)

- 출처: Shaikh, O., Chai, V., Gelfand, M. J., Yang, D., & Bernstein, M. S. (2024). Rehearsal: Simulating Conflict to Teach Conflict Resolution. CHI 2024(ACM). arXiv:2309.12309 (v1 2023-09-21, v2 2024-02-29)
- 발행 주체: Stanford University 연구진, ACM CHI Conference on Human Factors in Computing Systems
- URL: https://arxiv.org/abs/2309.12309 · 본문 https://arxiv.org/html/2309.12309v2
- 확인 내용:
  - 초록 인용: "Navigating conflict successfully is a skill -- one that can be learned through deliberate practice"
  - 참가자 **40명** 집단 간(between-subjects) 비교. 대조군은 같은 이론(IRP)의 **강의 자료**를 받음.
  - **대조군(강의 자료) 대비**: Rehearsal로 연습한 집단은 경쟁 전략 사용이 평균 **67% 적고**, 협력 전략 사용이 **2배**(초록·서론 "Compared to a control group, Rehearsal participants reduced their use of competitive strategies by an average of 67% while doubling their use of cooperative strategies."). 같은 집단의 전후 변화가 아니다(q1 검수 상-2 반영, 2026-12-30).
  - 참가자는 Prolific 크라우드워커(미국 성인). 직장인·영업직 표본이 아니다(q1 검수 하-7).
  - 최종 평가는 조건을 모르는 저자와의 **실시간 채팅 갈등**(6.2절): "a final, live conflict over chat with an author blinded to the participant's condition"
  - 연습 시간 상한 **25분**(6.1절): "a maximum of 25 minutes of total practice"
  - 한계(6.5절) 원문: "Occasionally, simulations feel overly scripted." / "Hallucinations, though mitigated by IRP, still appear." / 생성 대화가 "less diverse than they initially seem"
  - 효과 측정은 훈련 직후. 장기 유지 측정은 확인된 본문 범위에 없음.
- 사용 범위: 연습 효과의 근거 1건 + 한계(정형화·환각·다양성 부족). **표본 40명·단기 측정·갈등 대화(영업·고객응대 아님)**임을 함께 쓴다.

## S3. LLM 모의환자 + 자동 피드백 (의대생 문진)

- 출처: Holderried, F., Stegemann-Philipps, C., Herrmann-Werner, A., Festl-Wietek, T., Holderried, M., Eickhoff, C., & Mahling, M. (2024). A Language Model–Powered Simulated Patient With Automated Feedback for History Taking: Prospective Study. *JMIR Medical Education*, 10, e59213. doi:10.2196/59213
- 발행 주체: JMIR Publications · 2024-08-16
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC11364946/ (원 게재 https://mededu.jmir.org/2024/1/e59213)
- 확인 내용(초록 원문):
  - "A total of 1894 question-answer pairs from 106 conversations were included in our analysis."
  - "GPT-4's role-play and responses were medically plausible in more than 99% of cases." — 대화 앞 20%에서 뽑은 응답 410개로 잰 값(q1 원문 대조). 본문은 "평가한 응답의 99% 넘게"로 쓴다.
  - Table 2(q1 원문 대조): κ가 가장 낮은 항목은 **Current weight(κ 0.20)**. GPT는 체중 관련 질문만 있어도 "예", 사람은 실제 체중이 언급될 때만 "예"로 채점. 그 밖의 원인: 범주 겹침(Kidney/Urination, Stomach/Bowel), 출현 빈도가 낮은 항목의 통계적 효과(Blood disorders, Rheumatism). → 본문 사용 범위: "기준 정의가 애매하거나 겹치면 대화에 드러나는 항목에서도 갈린다". "드러나는 항목은 잘 맞힌다"는 근거 없음(q1 상-3).
  - "Interrater reliability between GPT-4 and the human rater showed "almost perfect" agreement (Cohen κ=0.832)."
  - "Less agreement (κ<0.6) detected for 8 out of 45 feedback categories" — 본문 Results에는 "8 out of 42"로 적혀 있어 **논문 내부 불일치**. 본문에는 분모를 쓰지 않고 "일부 항목"으로 쓴다.
  - 한계: "we did not measure any educational outcomes." 단일 모델·단일 사례·이진 채점.
  - 참여는 자발적·무보상.
- 사용 범위: "피드백 전체 일치도는 높게 나와도 항목별로 사람 판단과 어긋나는 영역이 있었다", "학습 효과는 재지 않았다". 의대생·문진 1개 사례임을 함께 쓴다.

## S4. NIST AI 600-1 생성형 AI 프로파일 — 컨퍼뷸레이션(환각)

- 출처: NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1)
- 발행 주체: 미국 국립표준기술연구소(NIST) · 2024-07-26
- URL: https://doi.org/10.6028/NIST.AI.600-1 · 소개 https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- 확인 내용: 제목·번호·발행일은 NIST 페이지에서 확인. 생성형 AI 고유 위험 목록에 "Confabulation"(자신 있게 서술된 틀리거나 거짓인 내용의 생성, 흔히 hallucination으로 불림)이 있음.
- ⚠ 검증 한계: PDF 텍스트 추출이 도구에서 실패해 **정의 문구는 원문 직접 대조 못 함**(2차 인용 다수 일치). 본문에는 정의를 따옴표로 옮기지 않고 "생성형 AI의 주요 위험 가운데 하나로 꼽는다" 수준으로만 쓴다. "고유 위험"은 원문이 "고유하거나 생성형 AI로 더 커지는 위험"으로 묶으므로 쓰지 않는다(q1 하-5).

## S6. 산업안전보건법 제41조 (고객응대근로자 보호)

- 출처: 산업안전보건법 제41조 및 같은 법 시행규칙 제41조 — 국가법령정보센터 https://www.law.go.kr/법령/산업안전보건법
- 근거 경로: 기발행 글 `C:\job\project\malgnblog\articles\customer-service-training-emotional-labor.md`(2026-12-11, law.go.kr 2026-12 기준 대조)
- 사용 범위: "산업안전보건법 제41조가 사업주에게 고객응대 매뉴얼과 보호 절차를 요구한다"는 한 문장과 링크까지. 세부 의무·벌칙은 링크한 글로 돌린다. 이번 원고 작성 중 조문을 새로 열어 대조하지는 않았다.

## S5. 개인정보보호위원회 — 생성형 AI 서비스 이용자를 위한 개인정보 보호 가이드

- 출처: 개인정보보호위원회, 「생성형 AI 서비스 이용자를 위한 개인정보 보호 가이드」
- 발행 주체: 개인정보보호위원회 · 발간 2026-05-19(지디넷코리아 보도) · 대한민국 정책브리핑 카드뉴스 게재 2026-07-10
- URL: https://m.korea.kr/multi/visualNewsView.do?newsId=148967924
- 확인 내용(정책브리핑 원문):
  - 항목 구성 6개: ① 입력한 내용의 AI 학습 활용 여부 ② 대화 기록 저장·삭제 설정 ③ 대화·문서 입력 시 개인정보 포함 여부 ④ 업무 자료·조직 내부 정보 입력 시 유의사항 ⑤ AI 답변에 개인정보가 포함된 경우 대응방법 ⑥ 외부 서비스 연동 기능 사용 시 주의사항
  - ③ 원문: "본인·가족·동료 등 제3자의 정보가 포함되어 있는지 점검하기"
  - ④ 원문: "소속 조직의 AI 서비스 이용 지침 확인하기" / "조직 내부 승인된 도구 활용하기" / "반출 승인 절차 준수하기"
- 사용 범위: 입력 점검 항목의 공식 근거. **법 조항·의무를 단정하지 않는다.** "사내 보안·법무 기준 확인"으로 닫는다.
- 참고(본문 미사용): 같은 위원회의 「생성형 AI 개발·활용을 위한 개인정보 처리 안내서」(2025-08-06, https://www.korea.kr/news/policyNewsView.do?newsId=148947194) — 사업자용.

---

## 수집했으나 쓰지 않은 것

- Taylor, Russ-Eft & Chan (2005) 행동모델링 훈련 메타분석(*Journal of Applied Psychology* 90, 692–709): 원문·초록 미확인, 연구 수(117편)는 2차 요약에서만 나옴 → 제외.
- JMIR 2025 e68486(LLM 가상환자 평가 재현성): 페이지 본문 로드 실패 → 제외.
- 업체 블로그·보도자료의 "성과 ○% 향상"류 수치: 규칙상 수집 대상 아님.

## 본문 레드라인

1. 위 S1~S5 밖의 수치를 쓰지 않는다.
2. S1·S2·S3를 "영업·고객응대에서 효과가 입증됐다"로 확장하지 않는다(대상: 고등교육 / 갈등 대화 40명 / 의대생 문진).
3. 개인정보·AI 관련 법 의무를 단정하지 않는다.
4. 맑은이러닝에 AI 롤플레잉 기능이 있다고 쓰지 않는다(`_product-lms.md`에 없음).
5. 상용 제품·업체 실명 금지.
