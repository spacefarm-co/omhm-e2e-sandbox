# AGENTS.md

- 이 저장소는 공개 저장소다. 코드, 커밋, PR 본문에 사내 정보(주소, 경로, 사람 이름, 모델·키 이름)를 쓰지 않는다.
- `agent/<작업-id>-<설명>` 브랜치에서만 작업하고 Draft PR을 연다. main push, force push, 머지는 하지 않는다.
- 완료 조건: `python3 -m unittest discover -s tests` 통과.
- Python 3.11+, 표준 라이브러리만.
- 커밋 작성자는 이 저장소의 로컬 git 설정(`omhm-agent`, noreply 이메일)을 쓴다. 전역 설정의 실명·회사 이메일로 커밋하지 않는다.
