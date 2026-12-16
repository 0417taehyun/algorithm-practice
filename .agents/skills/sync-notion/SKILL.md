---
name: sync-notion
description: 커밋 메시지에 (Work In Progress)가 있고 leetcode/<번호>/README.md에 아직 풀이가 없는 LeetCode 문제를 찾아, Notion의 [Taehyun] Task Resources 데이터베이스에 Resource가 Practice인 페이지("[LeetCode] <번호>. <제목> 풀이")로 만든다. Notion에 이미 있거나 풀이가 끝난 문제는 건너뛴다. 사용자가 풀다 만 LeetCode 문제를 Notion에 동기화해 달라고 할 때 사용.
allowed-tools: Bash(python3 .agents/skills/sync-notion/scripts/sync_notion.py *), mcp__notion__notion-query-data-sources, mcp__notion__notion-create-pages
---

# sync-notion

Claude Code, Codex, Antigravity에서 같이 쓰는 스킬이다. 원본은 `.agents/skills/sync-notion/`이고 `.claude/skills/sync-notion`은 여기로 가는 심볼릭 링크다.

Notion 작업은 Notion MCP로 한다. 도구 이름 앞부분은 에이전트마다 다르다(예. Claude Code는 `mcp__notion__notion-create-pages`). 이 문서는 `notion-query-data-sources`, `notion-create-pages`처럼 뒷부분만 쓴다. Notion MCP가 연결되어 있지 않으면 중단하고 사용자에게 연결을 요청한다.

## 고정 값

| 항목        | 값                                                       |
| ----------- | -------------------------------------------------------- |
| 데이터 소스 | `collection://ddd3961f-057c-4e64-bffc-106f87151775`       |
| 아이콘      | 👨‍💻 (`:man_technologist:`)                                 |
| Resource    | `Practice`                                               |

## 절차

### 1. Notion에 이미 있는 문제 번호 모으기

`notion-query-data-sources`를 rows 모드로 호출해 Name에 `LeetCode`가 들어간 행을 모두 가져온다. Resource 값은 따지지 않는다: 다른 Resource로 옮긴 페이지도 중복으로 친다. 응답에 `next_cursor`가 있으면 `start_cursor`로 넘겨 끝까지 받는다.

```json
{
  "data": {
    "mode": "rows",
    "data_source_url": "collection://ddd3961f-057c-4e64-bffc-106f87151775",
    "filter": {
      "type": "group",
      "operator": "and",
      "filters": [
        {"type": "property", "property": "Name", "propertyType": "title", "operator": "string_contains", "value": {"type": "exact", "value": "LeetCode"}}
      ]
    },
    "filter_properties": ["Name"],
    "limit": 100
  }
}
```

이 중 Name이 `[LeetCode]`로 시작하는 행에서만 바로 뒤의 `<번호>.` 번호를 뽑는다. 응답에서는 `\[LeetCode\]`처럼 이스케이프되어 보인다. 예. `\[LeetCode\] [<b>1992. Find All Groups of Farmland</b>](...)` → `1992`. `[LeetCode Data Structures and Algorithms] 01. Array I` 같은 행은 문제 페이지가 아니니 뺀다.

조회가 실패하면 여기서 멈춘다. 이 목록 없이 만들면 중복 페이지가 생긴다.

### 2. 만들 문제 고르기

1단계의 번호를 쉼표로 이어 넘긴다.

```bash
python3 .agents/skills/sync-notion/scripts/sync_notion.py candidates --existing <번호,번호,...>
```

스크립트는 JSON으로 `to_create`와 `skipped`를 출력한다. 판단 기준:

- `git log`에서 메시지에 `(Work In Progress)`가 들어간 커밋의 문제만 본다.
- README에 풀이가 있으면 `solved`로 건너뛴다. 풀이가 있다는 것은 `### ` 섹션 중 코드 블록이 비어 있지 않고, 제목이나 `> ` 메모에 `Limit Exceeded`, `wrong answer`, `Work In Progress` 같은 실패 표시가 없는 섹션이 하나라도 있다는 뜻이다.
- `--existing`에 있는 번호는 `already in Notion`으로 건너뛴다.

`to_create`가 비어 있으면 동기화할 문제가 없다고 보고하고 끝낸다.

### 3. 페이지 만들기

`notion-create-pages` 한 번으로 `to_create`를 모두 만든다. 페이지 URL을 바로 받도록 `allow_async`는 `false`로 둔다.

```json
{
  "parent": {"type": "data_source_id", "data_source_id": "ddd3961f-057c-4e64-bffc-106f87151775"},
  "allow_async": false,
  "pages": [
    {"icon": "👨‍💻", "properties": {"Name": "<to_create[i].name>", "Resource": "Practice"}}
  ]
}
```

- Name에는 스크립트가 준 `name`을 그대로 넣는다. 고치거나 다시 쓰지 않는다. 결과 제목은 `[LeetCode] 1992. Find All Groups of Farmland 풀이`이고, `1992. Find All Groups of Farmland`에 `https://leetcode.com/problems/find-all-groups-of-farmland/description/` 링크가 걸린다. 굵게 표시는 기존 페이지와 맞춘 것이다.
- 본문, Date, Task Tracker Items는 비워 둔다.
- 기존 Notion 페이지는 고치거나 지우지 않는다.

### 4. 보고

다음을 짧게 알린다. git 커밋은 하지 않는다.

- 만든 페이지: `번호. 제목`과 Notion URL
- 건너뛴 문제: `solved`와 그 밖의 이유는 번호와 이유를 쓰고, `already in Notion`은 개수만 쓴다.
