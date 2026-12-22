<!-- SIDECAR -->
# Track 11 — Overflow (staging, work, random)

> **This is not a training track.** It does not count toward overall progress.
> **Never "done."** You add lines here when something real happens that is not on tracks 01–10.
> **Do not plan weeks around this file.** Open it when staging breaks, a ticket appears, or you poke at something off-syllabus.

## Why this exists

Tracks 01–10 are the gym. Life is not only the gym. You will debug a staging deploy, chase a
weird prod-adjacent bug, try a tool because a coworker mentioned it, or spend a Saturday on
something that does not fit a set. If that work has nowhere to go, it either disappears or
it pollutes the syllabus with boxes that were never part of the program.

This file is the parking lot. Log the thing. Check it when you are done. If it later looks
like real training, move the lesson into the right track's `notes/` and leave a one-line
pointer here.

**Code and dumps** go in `work/11-overflow/<short-name>/`.
**Writeups** go in `notes/` only if you will reread them. Most overflow items do not need a note.

## How to add an item

Copy a line into the matching section. One line, one thing, dated if you want.

```markdown
- [ ] 2026-09-22 · staging · payment timeout on staging-api, need a repro
```

Check it when the thing is actually finished, not when you "looked at it."
Promote it if it belongs on 01–10: do the real set, then strike or check this line with
`(moved to Track 03)` so you do not do it twice.

Do not invent boxes in advance to make this look full. Empty sections are the healthy state.

---

## Inbox (unsorted)

Drop a line here first if you do not know which bucket it is. Move it later or leave it.

<!-- add items below this line -->
- [ ] 2026-09-22 · staging · 
---

## Staging

Deploys, env drift, "works locally / fails on staging", seed data, feature flags, the
staging database, logs from a shared cluster. This is the bucket you named.

<!-- add items below this line -->

---

## Work / tickets

On-call adjacent, tickets, reviews, "can you look at this for 20 minutes." Log it so the
week is honest. This is not a second Jira.

<!-- add items below this line -->

---

## Random tools and tangents

A CLI you tried, a blog you followed into a rabbit hole, Bluetooth for fun, a one-off
script. If it becomes a habit, it probably belongs on Track 01 or 07 instead.

<!-- add items below this line -->
- [x] 2026-10-23 · Reading database frameworks and sst blog from bit and bytes 
- [x] 2026-12-12 · python · Learnt about tests and `pytest`, and how to write code with TDD (red → green → refactor)
---

## Side experiments

Weekend toys that are not capstones. If it grows a README and a failure writeup, it may
belong under Track 10. Until then it lives here.

<!-- add items below this line -->
<!-- Spark local cluster block (2026-12-03). Promote when done: items tagged 09/3.3a -> new "Set 3.3a Spark hands-on basics" in Track 09 (before the RDD item); items tagged 06/4.3 -> Track 06 Set 4.3. -->
- [ ] 2026-12-03 · spark · [09/3.3a] SparkSession in `local[*]` first, then point the same code at the Docker cluster
- [ ] 2026-12-03 · spark · [09/3.3a] Read CSV, JSON and Parquet. Compare schema inference vs an explicit schema (cost + type surprises)
- [ ] 2026-12-03 · spark · [09/3.3a] Write with `mode` (overwrite/append) and `partitionBy`. Inspect the output dir: one file per partition, `_SUCCESS`, what `coalesce(1)` costs you
- [ ] 2026-12-03 · spark · [09/3.3a] Small-files rep: write ~10,000 tiny files, read them back, measure the penalty. Fix by compaction
- [ ] 2026-12-03 · spark · [09/3.3a] Basic DataFrame ops (`select`/`filter`/`groupBy`/`agg`/`join`) plus `explain()` on a trivial query. Link to Track 09 Set 1.3 row-vs-column rep (Parquet is that rep)
- [ ] 2026-12-03 · spark · [06/4.3] Compose cluster: 1 master + 3 workers, each worker capped with `cpus` and `SPARK_WORKER_CORES`/`MEMORY`. Check `.wslconfig` memory so the caps fit inside WSL2
- [ ] 2026-12-03 · spark · [06/4.3] Shared storage rep: show a worker failing to read a file that exists only on the driver container. Fix with a shared volume or MinIO and write down why
- [ ] 2026-12-03 · spark · [06/4.3] Scaling experiment: same job on `local[2]`, 1 worker x 2 cores, 3 workers x 2 cores. Predict first, then plot runtime vs total cores. Explain the flattening past physical cores using the Spark UI (shuffle, skew, driver overhead)
- [ ] 2026-12-03 · spark · [06/4.3] Fault rep: `docker kill` a worker mid-job. Watch the Spark UI recompute lost partitions from lineage and finish correctly. Link to the RDD paper (Track 09 Set 3.3)
- [ ] 2026-12-13 · spark · [06/4.3] Orchestrate the cluster properly in `compose.yaml`: healthcheck on master (UI port 8080), workers `depends_on: service_healthy`, worker count via `--scale` vs named services. Prove `docker compose down -v && up` rebuilds it identically, all workers registered in the master UI
- [ ] 2026-12-13 · spark · [09/3.3a] Generate the dataset ON the cluster: `spark.range(N)` + random columns (include one deliberately skewed key, ~80% in one value) written as CSV to the shared volume. Expect many `part-*.csv`, not one file. Record rows, size on disk and write time
- [ ] 2026-12-13 · spark · [09/3.3a] Merge to a single CSV file (`coalesce(1)`), measure the cost vs the partitioned write, and say why one file defeats the cluster. Then round trip: read the CSV back, write Parquet, compare size and scan time. Keep the skewed data for the Track 06 skew rep

---

## Maybe belongs on a real track

You started something here and then realized it *is* Git / Postgres / Linux. Park the
pointer, then go do the actual set.

<!-- add items below this line -->



Namespace, docker compose , spark ui , jupyter 