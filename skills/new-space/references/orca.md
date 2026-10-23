# Orca 생성과 handoff

`orca-cli` resolver로 실행 파일을 선택한 뒤 다음 helper에 실행 파일, 설치된 stub, 이 스킬의
`SKILL.md`와 이 reference를 contract file로 전달합니다.

```text
python3 <skill-directory>/scripts/context_cache.py orca-guide \
  --orca-executable <selected-executable> \
  --stub-file <installed-orca-cli-skill>/SKILL.md \
  --contract-file <skill-directory>/SKILL.md \
  --contract-file <skill-directory>/references/orca.md
```

`status: hit`이면 출력된 recipe가 실행 파일 정체성·버전, stub hash, new-space 계약 hash와
일치하므로 이번 세션에서 재사용합니다. 사용자가 승인한 이 최적화에 따라 new-space 안에서만
이 유효한 cache hit로 Orca 가이드 원문 재조회를 대체합니다. `status: needs-review`이면 출력된 version-matched 전체
guide를 읽고 new-space에서 실제로 사용할 명령, flag와 JSON 경로만 별도 recipe 파일에
정리합니다. 출력된 guide hash와 함께 다음 명령으로 연결해야 이후부터 hit가 됩니다.

```text
python3 <skill-directory>/scripts/context_cache.py orca-remember \
  --orca-executable <selected-executable> \
  --stub-file <installed-orca-cli-skill>/SKILL.md \
  --contract-file <skill-directory>/SKILL.md \
  --contract-file <skill-directory>/references/orca.md \
  --guide-sha256 <reviewed-guide-sha256> \
  --recipe-file <reviewed-recipe-file>
```

캐시는 저장소 밖 사용자 cache에 있으며 원문과 검토한 recipe를 함께 보관합니다. recipe를
정리하는 임시파일도 저장소 밖에 둡니다. 기본 위치는 `~/.cache/new-space`이고
`XDG_CACHE_HOME`으로 바꿀 수 있습니다. Orca 명령이
실패하면 같은 `orca-guide` 명령에 `--refresh`를 붙여 원문부터 다시 검토합니다. refresh 실패는
기존 recipe를 무효화합니다. 원인을 확인하고 현재 상태를 다시 조회하며, 생성 명령을 자동으로
재실행하거나 worktree를 중복 생성하지 않습니다. 외부 `orca-cli` stub는 수정하지 않습니다.

## 프로젝트 종류와 repo 확인

현재 프로젝트의 Git top level 여부와 `repo list --json`의 exact absolute path 및 `kind`를 함께
확인합니다. 기본 checkout을 포함한 Git 프로젝트는 Git worktree 흐름을 사용합니다. Git
저장소가 아니면서 exact path가 `kind: folder`인 repo는 folder workspace 흐름을 사용합니다.
미등록 non-Git 경로는 첫 Question을 받은 뒤 CLI로 등록하지 않고 사용자에게 앱의 "Open as
Folder" 등록을 안내합니다(아래 「folder 프로젝트 등록」).

## folder 프로젝트 등록

Orca 1.4.237에서 시험한 CLI 경로는 둘 다 Git이 아닌 새 폴더를 등록하지 못했습니다.

- `orca repo add --path <absolute-folder> --json`: kind 옵션이 없어 git 검사를 거치고
  `Not a valid git repository`로 거절합니다.
- `orca project setup-existing-folder --project <id> --host local --path <absolute-folder> --kind folder --json`:
  새 project id로 실행하면 `Imported folder does not match the selected project identity.`로
  거절합니다. project id는 provider 식별자나 그 폴더의 Git remote와 맞아야 하는데, Git이 아닌 새
  폴더에는 맞출 식별자가 없습니다. 실패한 실행은 project, setup, repo 목록을 바꾸지 않았습니다.

그래서 Question으로 앱에서 폴더를 추가하고 "Open as Folder"를 고르도록 안내합니다. 완료 답을
받으면 `repo list --json`을 다시 읽고 exact path, `kind: folder`, repo id를 확인합니다. 찾지
못하거나 같은 경로가 다른 kind로 나오면 중단합니다. non-Git 경로를 raw Git 저장소나 linked
worktree로 바꾸지 않습니다.

## 첫 Question 전 실행 설정 확인

첫 Question을 만들기 전에 이 스킬을 실행 중인 현재 대화의 provider와 model을 session
metadata에서 확인합니다. provider가 effort를 지원하면 현재 값도 확인합니다. 현재 세션의 실효
metadata에서 `approval_policy`와 `sandbox_mode`도 확인하고, Codex CLI가 지원하는 값이면 handoff
때 각각 `-a <approval_policy>`와 `-s <sandbox_mode>`로 전달합니다. `never`,
`danger-full-access`처럼 특정 값을 고정하거나 확인되지 않은 값을 추측하지 않습니다. 이 확인은
읽기 전용이며 Orca 상태를 바꾸지 않습니다.

확인 결과는 첫 Question에 다음처럼 반영합니다.

- effort만 알 수 없으면 “effort는 확인되지 않아 새 세션 기본값을 사용한다”는 사실을 함께
  표시하고 따로 묻지 않습니다.
- approval policy 또는 sandbox mode를 알 수 없거나 CLI가 해당 인자를 지원하지 않거나 일부만
  표현할 수 있으면 그 한계를 함께 표시하고, 새 세션의 기본값을 사용할지 선택받습니다. 예를 들어
  `workspace-write`만 전달할 수 있고 네트워크 허용이나 추가 쓰기 경로 같은 별도 제한을 표현할 수
  없다면 그 한계를 알리고 mode만으로 완전한 권한 승계를 주장하지 않습니다.
- model 자체를 알 수 없으면 같은 model이라고 주장하지 말고 필요한 값만 함께 묻습니다.

handoff 여부가 요청이나 저장 선호로 이미 정해졌어도 위 질문이 필요하면 그 질문만 첫
Question으로 받습니다.

## Git worktree 생성

`worktree current --json` 또는 `repo list --json`에서 정확한 Git repo를 확인합니다. 독립 작업은
`--no-parent`, 명시된 stacked 작업은 `--parent-worktree active`로 생성합니다. 확정한 base를
`--base-branch`로 전달하고 `--json`을 사용합니다. agent handoff는 첫 Question에서 선택받고
검증 뒤에 실행하므로 `--agent`와 `--prompt`를 넣지 않습니다.

성공 envelope에서 exact full id, path, branch를 한 번 파싱해
`scripts/new_space.py finalize --apply`에 전달합니다.

현재 Orca에는 공식 Git branch rename 명령이 없습니다. `finalize`는 생성 결과와 일치하는 새
linked worktree가 clean이고 base가 정확하며 target branch가 없을 때만 `git branch -m`을
수행합니다. 디렉터리명과 Orca display name은 바꾸지 않습니다. 이후 `worktree show`의
`branch`/`git.branch`와 `head`/`git.head`를 Git 결과와 대조합니다. 이 readback까지 통과해야
생성이 성공한 것으로 봅니다.

## folder workspace 생성

readback한 folder repo id를 사용해 독립 workspace를 생성합니다. branch와 base 개념이 없으므로
`--base-branch`를 붙이지 않습니다.

```text
orca worktree create --repo id:<repo-id> --name <task-name> --no-parent --json
```

stacked/parent는 사용자가 명시한 경우에만 version-matched 가이드에서 확인한 parent 옵션을
`--no-parent` 대신 사용합니다. `--agent`와 `--prompt`는 넣지 않습니다. 성공 envelope에서 exact
full id와 path를 한 번 파싱합니다. full id가 `<repo-id>::<path>::workspace:<id>` 형태여도 줄이거나
재구성하지 않습니다.

다음 read-only 검증을 실행합니다.

```text
python3 <skill-directory>/scripts/new_space.py workspace-verify \
  --worktree <created-path> \
  --repo-id <repo-id> \
  --worktree-id <exact-full-worktree-id> \
  --orca-executable <selected-executable>
```

helper는 같은 실행 파일로 `repo show --repo id:<repo-id> --json`과 full id의 `worktree show
--json`을 호출합니다. 두 성공 envelope에서 exact repo id/path, `kind: folder`, worktree의 exact
id/path와 `repoId`, `isMainWorktree: false`, 빈 `branch`/`head`와 빈 `git.branch`/`git.head`를
확인합니다. folder workspace가 원래 folder와 같은 path를 쓰는 Orca 계약에 따라 repo와
worktree path도 `--worktree`와 대조합니다. exit 0, `ok: true`, `workspace_kind: folder`가 모두
확인되지 않거나 Git worktree 상태가 나오면 생성 성공으로 처리하지 않습니다. 이 검증은 Git
명령을 호출하지 않습니다.

기본값은 `--path-host local`이며 helper 실행 호스트에서 path가 실제 디렉터리여야 합니다. Orca
실행 파일이 paired remote host를 대상으로 하고 그 path가 helper host에 보이지 않는다는 사실을
확인한 경우에만 `--path-host remote`를 추가합니다. remote 모드는 worktree `hostId`가 문자열이고
`local`이 아닌 경우에만 로컬 존재 검사 대신 서로 일치하는 두 Orca readback을 권위로 사용합니다.

## 동의 후 handoff

생성 전 첫 Question에서 **시작하고 핸드오프**를 선택했고 생성·검증이 성공한 경우에만 생성·검증에 사용한 exact full id에 새
terminal을 만듭니다. Git과 folder workspace 모두 id를 줄이거나 path로 대체하지 않습니다.
새 workspace를 다시 만들지 않고 기본 terminal도 삭제하지 않습니다.

첫 Question 전에 확인한 provider, model, effort와 첫 Question에서 받은 선택으로 agent
command를 만듭니다. 확인된 `approval_policy`와 `sandbox_mode`는 지원되는 Codex CLI 인자로
전달합니다. 생성 뒤 설정을 다시 확인하거나 같은 질문을 반복하지 않습니다.

현재 가이드에서 확인한 `terminal create --worktree id:<full-id> --command ... --json`을 실행하고
응답을 한 번 파싱해 정확한 새 handle을 얻습니다. `terminal wait --for tui-idle`이 성공하면
추가 `terminal read`로 준비 상태를 반복 추측하지 않고 같은 handle에 `terminal send`를 한 번만
실행합니다. stale handle이면 한 번 다시 조회해 교체된 handle만 사용하며 중복 전송하지 않습니다.

전달문에는 목표, 결정, 현재 상태, 남은 작업, 검증 결과, worktree·branch·base·commit을
요약합니다. 원래 worktree가 dirty였다면 그 변경이 새 checkout에 자동 복사되지 않았다는 점도
알립니다. 원문 대화를 파일로 저장하지 않습니다. 전송이 성공하면 full handoff로 처리하고 원래
agent는 새 agent를 감시하지 않고 종료합니다.
