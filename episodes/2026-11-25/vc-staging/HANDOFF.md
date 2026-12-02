# Vaultcast publish: 2026-11-25-small-models (Small Models, Real Systems #9)
25 Nov 2026 ~07:49 CET: Spotify + blog DONE. Vaultcast PARTIAL.

Done:
- Transcript uploaded to Vaultcast folder 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57:
  2026-11-25-small-models.transcript.json  id 16nq9Vlf8644jvxpgum5w_AE5n5WC2QsU (7,885 bytes, re-downloaded, byte-identical, not shared)
- Cover already in folder: small-models-real-systems.jpg (10ve9gLcqTfSf_2272Utz2sctIMWkoSLY)
- m4a built: /workspace/mylari-digest/episodes/2026-11-25/2026-11-25-small-models.m4a (5,346,755 bytes, AAC 128k, 311.35 s -> durationSeconds 311)
- Staged entry (with showId/kind/summary/topics/headline): vc-staging/entry.json (7 chapters, 14 timeline items)

Blocked: executor has no cursor UploadFile; Drive create_file caps ~750 KB (hard rule: never base64/slim audio).

Remaining (in order):
1. UploadFile /workspace/mylari-digest/episodes/2026-11-25/2026-11-25-small-models.m4a -> folderId 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57
   (do NOT re-upload the transcript; it is already there)
2. mkdir /workspace/vaultcast/.catalog.lock (owner file), download CURRENT catalog.json (id 1HrVWva_lPH0sPo7czXHeYVC7xchkUVcs).
3. In show small-models-real-systems append entry.json minus showId/kind/summary/topics/headline (same shape as 2026-11-18-small-models).
   Keep playbackControl as is ("15-seconds"/unset).
4. Verify audioFile, imageFile, transcriptFile exist in folder (list all pages), overwrite catalog.json in place
   (update_file_content, application/json), re-download, confirm exactly one catalog.json, release lock.
5. API (cd /tmp/vc && git pull -q; set -a; . /workspace/vaultcaster/.secrets/vaultcast-api.env; set +a):
   python3 server/vaultcast_publish.py put-episode --from-staging /workspace/mylari-digest/episodes/2026-11-25/vc-staging
   python3 server/vaultcast_publish.py backfill-transcripts /workspace/mylari-digest/episodes/2026-11-25/vc-staging/2026-11-25-small-models.transcript.json
   python3 server/vaultcast_publish.py readable-from-transcript --episode 2026-11-25-small-models --transcript /workspace/mylari-digest/episodes/2026-11-25/vc-staging/2026-11-25-small-models.transcript.json
   python3 server/vaultcast_publish.py get | grep -c '"2026-11-25-small-models"'   # >= 1

## DONE 25 Nov 2026 ~08:08 CET (executor)
- m4a in folder: 1292GFvq_IcSYQv6n4xg7XH33SYEg5rA9 (5,346,755 bytes, matches local)
- Lock: BuffMastet held it from 07:50:48 with no catalog write; taken over as stale at 08:06 (>15 min rule). Released 08:08:13.
- catalog.json 1HrVWva_lPH0sPo7czXHeYVC7xchkUVcs overwritten in place: 303,395 -> 306,606 bytes, re-download byte-identical, exactly one catalog.json, small-models 9 eps, other shows unchanged, playbackControl 15-seconds. Work files: /workspace/vaultcast/work-1125/
- API: put-episode updated; transcript blocks=26; readable sections=7; get count 1.
