# Vaultcast publish: 2026-12-02-small-models (Small Models, Real Systems #10)
2 Dec 2026 ~08:00 CET: Spotify + blog DONE. Vaultcast PARTIAL.

Done:
- Transcript uploaded to Vaultcast folder 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57:
  2026-12-02-small-models.transcript.json  id 1JzlwUnc7WgCYPl2vk8HSQgstBisQ8qsi (7,812 bytes, re-downloaded, byte-identical, not shared)
- Cover already in folder: small-models-real-systems.jpg (10ve9gLcqTfSf_2272Utz2sctIMWkoSLY)
- m4a built: /workspace/mylari-digest/episodes/2026-12-02/2026-12-02-small-models.m4a (5,258,776 bytes, AAC 128k, 306.0 s -> durationSeconds 306)
- Staged entry (with showId/kind/summary/topics/headline): vc-staging/entry.json (7 chapters, 14 timeline items; heading starts == chapter starts)

Blocked: executor has no cursor UploadFile; Drive create_file caps ~750 KB (never base64/slim audio).

Remaining (in order):
1. UploadFile /workspace/mylari-digest/episodes/2026-12-02/2026-12-02-small-models.m4a -> folderId 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57
   (do NOT re-upload the transcript; it is already there)
2. mkdir /workspace/vaultcast/.catalog.lock (owner file), download CURRENT catalog.json (id 1HrVWva_lPH0sPo7czXHeYVC7xchkUVcs).
3. In show small-models-real-systems append entry.json minus showId/kind/summary/topics/headline (same shape as 2026-11-25-small-models).
   Keep playbackControl as is ("15-seconds").
4. Verify audioFile, imageFile, transcriptFile exist in folder (list all pages), overwrite catalog.json in place
   (update_file_content, application/json), re-download, confirm exactly one catalog.json, release lock.
5. API (cd /tmp/vc && git pull -q; set -a; . /workspace/vaultcaster/.secrets/vaultcast-api.env; set +a):
   python3 server/vaultcast_publish.py put-episode --from-staging /workspace/mylari-digest/episodes/2026-12-02/vc-staging
   python3 server/vaultcast_publish.py backfill-transcripts /workspace/mylari-digest/episodes/2026-12-02/vc-staging/2026-12-02-small-models.transcript.json
   python3 server/vaultcast_publish.py readable-from-transcript --episode 2026-12-02-small-models --transcript /workspace/mylari-digest/episodes/2026-12-02/vc-staging/2026-12-02-small-models.transcript.json
   python3 server/vaultcast_publish.py get | grep -c '"2026-12-02-small-models"'   # >= 1

## DONE 2 Dec 2026 ~07:58 CET (executor)
- m4a in folder (uploaded by parent): 1Z3QWU0JOC-AKoYI0FlLkKvhfixPqzn1_ (5,258,776 bytes, matches local)
- Lock taken 07:55:18 (free), released 07:57:23.
- catalog.json 1HrVWva_lPH0sPo7czXHeYVC7xchkUVcs overwritten in place: 316,511 -> 319,620 bytes, re-download byte-identical, exactly one catalog.json, small-models 10 eps, other shows unchanged, playbackControl 15-seconds. All catalog file refs present (526 files listed over 3 pages). Work files: /workspace/vaultcast/work-1202/
- API: put-episode updated; transcript blocks=26; readable sections=7; get count 1 (kind weekly, headline stored).
