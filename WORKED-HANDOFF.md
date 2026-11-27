# Worked handoff / 可运行的跨目录交接例

The [NOAA case](example/CASE.md) preserves a scoped A→B→C research lineage. [Historical registration and method creation](ENTRY-EXAMPLES.md) exercise the reference writer. This additional **technical** example demonstrates the community layout, not another scientific result.

Open [examples/catalog-handoff/HANDOFF.md](examples/catalog-handoff/HANDOFF.md). Its catalog contains a new receipt and the exact receipt payload, depending on the existing method ni:///sha-256;Y6Uqk6IsVmuf45ZuiM8-EAu08lAXsAL7cL9NkLsjpZ4 and its Skill ni:///sha-256;RKCXh8Alj_i5fxgPaiYC7awe5vcqZeCKvI4edtVd9d0. The source descriptor fixes the original catalog digest 1b5b6a0ac2639eee6a1d81fc9060716eeddc68d20685df370cefef004cdecc73. All referenced files are present in this candidate's sample directory except when intentionally simulating a missing source.

From the release root, the reference CLI can load both catalogs (the base sample catalog is loaded by default):

```sh
python -B ans.py --source examples/catalog-handoff/catalog.json find catalog-handoff
python -B ans.py --source examples/catalog-handoff/catalog.json check 'ni:///sha-256;8hKLd8JTA_9Y0yOToib0o3qBJwKGRSYV9xgYE85GbYc'
python -B ans.py --source examples/catalog-handoff/catalog.json show 'ni:///sha-256;8hKLd8JTA_9Y0yOToib0o3qBJwKGRSYV9xgYE85GbYc' --payload
```

If the source catalog is in another store, retrieve it at the descriptor's pinned snapshot first and pass an extra --source path. Do not silently replace the method by a name-equivalent version.

During staging an independent narrow byte/role/dependency checker actually verified the receipt with the two catalogs. It found unresolved dependencies when the base source was omitted, rejected changed Skill bytes and a genuinely malformed record-role consumption of the Skill bytes, retained a diagnostic but accepted the valid method under a misleading directory role hint, and recovered with a good mirror. The above CLI commands are reproducible instructions; this staging check did not rerun the reference CLI, did not execute the Skill, and is not a scientific review or public multi-user test.