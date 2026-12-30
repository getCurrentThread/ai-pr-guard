# ai-pr-guard

[English](README.md) | 한국어

AI 코딩 에이전트가 **사람의 확인 없이 PR을 올리지 못하게** 하는 저장소 템플릿입니다.

![에이전트가 만든 변경이 먼저 사용자에게서 멈춥니다. 사용자가 diff를 읽고 승인하면 GitHub에 PR로 올라가고, pr-gate를 통과하면 master에 들어갑니다.](docs/overview-animated.ko.svg)

## 세 단계로 막습니다

| 단계 | 파일 | 하는 일 | 한계 |
|---|---|---|---|
| 1. 규칙 | `AGENTS.md`, `CLAUDE.md` | diff를 보여주고 승인받은 뒤에만 PR을 만들게 함 | 에이전트가 놓칠 수 있음 |
| 2. 권한 | `.claude/settings.json` | push와 PR 생성 전에 확인을 받고, 병합은 막음 | Claude Code에만 적용. 명령 형태로 거르므로 우회할 수 있음 |
| 3. GitHub | `pr-gate`, 브랜치 보호 | 필수 항목이 빈 PR은 병합하지 못하게 함 | PR 생성 자체는 막지 못함 |

## pr-gate가 보는 것

![PR 본문의 항목이 하나씩 체크되고 검증 항목이 채워집니다. 모두 채워지기 전에는 pr-gate가 실패하고, 채워지면 통과합니다.](docs/pr-gate-animated.ko.svg)

`pr-gate`는 체크 여부만 봅니다. 정말로 읽었는지는 알 수 없으므로 리뷰를 대신하지 않습니다.

## 새 저장소에 쓰기

1. 이 페이지에서 **Use this template**을 눌러 저장소를 만듭니다.
2. 브랜치 보호를 켭니다. 이 설정은 템플릿으로 복사되지 않아 저장소마다 한 번 실행해야 합니다.
   저장소 관리자 권한과 [GitHub CLI](https://cli.github.com)가 필요합니다.

   ```sh
   scripts/protect-master.sh OWNER/REPO      # 혼자 쓸 때
   scripts/protect-master.sh OWNER/REPO 1    # 다른 사람의 승인 1개를 요구할 때
   ```

![브랜치 보호를 켜면 master로 직접 push하는 것은 막히고, pr-gate를 통과한 PR만 들어갑니다.](docs/protect-master-animated.ko.svg)

켜고 나면 기본 브랜치에 직접 push할 수 없습니다. 끄려면 저장소의 Settings → Rules → Rulesets에서 지웁니다.

## 기존 저장소에 쓰기

`AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.github/`, `scripts/`를 복사합니다.
같은 이름의 파일이 있으면 덮어쓰지 말고 내용을 합치세요. `pr-gate`는 기본 브랜치에 들어간 뒤부터 동작합니다.

`*.ko.md`는 한국어 번역입니다. PR 템플릿을 한국어로 쓰려면 `.github/pull_request_template.md`를 한국어판 내용으로 바꾸세요.

## 바꾸기

- 필수 체크 항목: `.github/pull_request_template.md`의 `gate:` 표시와 `.github/scripts/check_pr.py`의 `REQUIRED`를 함께 고칩니다.
- 확인 없이 허용할 명령: `.claude/settings.json`의 `ask`에서 지웁니다.
- Dependabot PR은 검사를 건너뜁니다. `.github/workflows/pr-gate.yml`에서 바꿀 수 있습니다.

테스트: `python3 -m unittest discover tests`

[Strata](https://github.com/Niko1221/Strata)의 기여 규칙에서 아이디어를 얻었습니다.
