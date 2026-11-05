export const meta = {
  name: 'magireco-read-lane',
  description: 'Read Magia Record scenario chunks and write structured lore notes (one lane of the corpus)',
  phases: [{ title: 'Read', detail: 'one agent per chunk writes /home/user/notes/<chunk>.json' }],
}
phase('Read')
const chunks = args.chunks
const res = await pipeline(chunks, (c) => agent(
  `請先讀 /home/user/work/READER_SPEC.md，並嚴格照它執行。你負責的分塊檔案是 /home/user/chunks/${c}.txt，把筆記寫到 /home/user/notes/${c}.json。角色對照表在 /home/user/work/roster.tsv。要完整讀完整個分塊（分多次 Read，直到最後一行），寫完要用 python3 驗證 JSON 合法。最後只回一行狀態。`,
  { label: `read:${c}`, phase: 'Read' }
))
return chunks.map((c, i) => `${c}: ${res[i] ? String(res[i]).slice(0, 120) : 'FAILED'}`)
