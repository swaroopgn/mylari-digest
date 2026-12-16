# Vaultcast publish: 2026-12-16-small-models (Small Models, Real Systems #12)
16 Dec 2026 ~08:00 CET: Spotify + blog DONE. Vaultcast PARTIAL.

Done:
- Transcript uploaded to Vaultcast folder 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57:
  2026-12-16-small-models.transcript.json  id 1N8u-davCIVSZXsbD6lN2Ph6HsShGq2Dl (8,435 bytes)
  The first upload came back with one block id changed ("training-data" became "training data");
  fixed by overwriting in place (update_file_content). Re-downloaded copy is byte-identical to local.
- Cover already in folder: small-models-real-systems.jpg (10ve9gLcqTfSf_2272Utz2sctIMWkoSLY)
- m4a built: /workspace/mylari-digest/episodes/2026-12-16/2026-12-16-small-models.m4a
  (5,991,164 bytes, AAC ~136 kbps, 348.86 s -> durationSeconds 349 = 5:49)
  sha256 f5ebe16dc158eecbfb692263b0290572239034dc51683abc0665626588bdb0f9
- Staged entry (with showId/kind/summary/topics/headline): vc-staging/entry.json
  (7 chapters, 14 timeline items, camelCase keys; heading starts == chapter starts)
- Catalog NOT touched, lock NOT taken.

Blocked: executor has no cursor UploadFile; Drive create_file caps ~750 KB (never base64/slim audio).

Remaining (in order):
1. UploadFile /workspace/mylari-digest/episodes/2026-12-16/2026-12-16-small-models.m4a -> folderId 12eh1m2JmEk_mOdMm40KyPbth5Afsgl57
   (do NOT re-upload the transcript; it is already there). Check the uploaded size is 5,991,164 bytes.
2. mkdir /workspace/vaultcast/.catalog.lock (owner file), download CURRENT catalog.json (id 1HrVWva_lPH0sPo7czXHeYVC7xchkUVcs).
   Note: the Drive connector's download/read output is truncated at ~6.6 KB in this environment;
   the 2 Dec run saved the full file (work-1202). Make sure the full 336 KB catalog is obtained.
3. In show small-models-real-systems append entry.json minus showId/kind/summary/topics/headline
   (same shape as 2026-12-02-small-models). Keep playbackControl as is ("15-seconds").
   Note: 2026-12-09-small-models (#11) is NOT in Vaultcast (absent from the API metadata and the Drive folder).
4. Verify audioFile, imageFile, transcriptFile exist in folder (list all pages), overwrite catalog.json in place
   (update_file_content, application/json), re-download, confirm exactly one catalog.json, release lock.
5. API (cd /tmp/vc && git pull -q; set -a; . /workspace/vaultcaster/.secrets/vaultcast-api.env; set +a):
   python3 server/vaultcast_publish.py put-episode --from-staging /workspace/mylari-digest/episodes/2026-12-16/vc-staging
   python3 server/vaultcast_publish.py backfill-transcripts /workspace/mylari-digest/episodes/2026-12-16/vc-staging/2026-12-16-small-models.transcript.json
   python3 server/vaultcast_publish.py readable-from-transcript --episode 2026-12-16-small-models --transcript /workspace/mylari-digest/episodes/2026-12-16/vc-staging/2026-12-16-small-models.transcript.json
   python3 server/vaultcast_publish.py get | grep -c '"2026-12-16-small-models"'   # >= 1
