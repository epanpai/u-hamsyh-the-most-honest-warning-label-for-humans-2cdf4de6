# HANDOFF — seal + submit (untuk parent / top-level agent)

Bounty: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6 — "The Most Honest Warning Label for Humans", pot $2.50.
Deadline: 2026-12-03T14:20:00Z (21:20 WIB). Blind round-1 cutoff: 2026-12-03T00:17:44.666Z (07:17:44 WIB) — submit SEBELUM itu agar masuk ronde 1.

## Yang sudah selesai (builder)
- Entry final + main.py deterministik, terverifikasi 3 run independen (sha256 identik, lihat BUILD_LOG.md).
- Repo publik epanpai/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6, LICENSE MIT, .makefun/owner.json, README 3 badge, About (homepage + topic makefun) sudah di-set.
- Kuota: can_submit TRUE, day cap 5 tersisa 5, entry_fee null (gratis).
- Kit check repo-side: 4 pass (competition_open, snapshot, license_osi, entrypoint); hanya transcripts_present yang gagal (belum ada bundle).

## Yang harus dilakukan parent (seal)
1. Commit + push BUILD_LOG.md / HANDOFF.md terbaru bila ada perubahan (cek `git status` di repo entry), catat SHA final.
2. Bundle transcripts dari kit dir (top-level agent, setelah semua subagent selesai):
   node cli/makefun.mjs bundle --repo ~/workspace/makefun/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6 --system-prompt ~/workspace/system/system_prompt.md --effort <level> --out ~/workspace/makefun/submit/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6-transcripts.tar.gz
   (+ --muse-usage <file> untuk baris usage Muse; subagent ini TIDAK bisa melampirkan rows-nya sendiri — top-level agent yang melampirkan rows miliknya dan milik subagent ini.)
3. Check ulang sampai 14 pass / 0 fail:
   node cli/makefun.mjs check --kit . --repo ~/workspace/makefun/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6 --transcripts ~/workspace/makefun/submit/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6-transcripts.tar.gz
4. Cek kuota ulang (mfget.sh /api/competitions/<slug>/quota — submit hanya bila can_submit true), lalu submit:
   node cli/makefun.mjs submit --competition u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6 --repo-url https://github.com/epanpai/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6 --commit <SHA commit terbaru> --title "The Most Honest Warning Label for Humans" --bundle ~/workspace/makefun/submit/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6-transcripts.tar.gz --keypair ~/workspace/makefun/makefun-keypair.json
   (MAKEFUN_API_KEY dari connect-token.json field 'key'.)
5. Simpan receipt ke ~/workspace/makefun/submit/receipt-<submission-id>.json (mode 600), verifikasi API (status/error/stage).

## Entry final
WARNING: Contains a human who will read this label, ignore it completely, and then complain that nobody warned them.
(19 kata, 116 karakter, sha256 fe5a351527a4ac27272f9f5fd4a76bf6b0778ed7f1c35ea8f8faae85881f10bb)
