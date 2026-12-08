"""Publish the complete corpus through the pinned Explorer large-corpus interfaces."""

import argparse
import gzip
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

from build import compressed
from corpus import NS, ROOT, STAMP, digest, json_bytes
from curriculum import Reader


def groups(items, size):
    for start in range(0, len(items), size):
        yield items[start : start + size]


def build(root, tooling):
    script = tooling / "scripts/build_uk_government_api_okf.py"
    expected = json.loads((ROOT / "source/explorer-lock.json").read_text())[
        "search_builder_sha256"
    ]
    if digest(script.read_bytes()) != expected:
        raise ValueError("Pinned Explorer search builder differs")
    spec = importlib.util.spec_from_file_location("explorer_reference_search", script)
    lib = importlib.util.module_from_spec(spec)
    import sys

    sys.modules[spec.name] = lib
    spec.loader.exec_module(lib)
    artifacts = {}

    def put(path, obj, pack=False):
        data = obj if isinstance(obj, bytes) else json_bytes(obj)
        if pack:
            data = compressed(data)
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(data)
        ref = {"path": path, "bytes": len(data), "sha256": digest(data)}
        artifacts[path] = ref
        return ref

    reader = Reader(root)
    snapshot = reader.manifest["source_revision"]
    entries = []
    records = []
    buckets = defaultdict(dict)
    facet_counts = defaultdict(Counter)
    routes = json.loads((root / "data/iri-routes.json").read_bytes())
    for i, row in enumerate(reader.rows):
        slug, title, primary, facets, _, excerpt, _types = row
        r = reader.read(slug)
        path = routes[r["iri"]]
        url = r["source"][0]["resource"]
        entry = {
            "route": path,
            "iri": r["iri"],
            "label": title[:510].strip(),
            "language": "en-GB",
            "type": primary,
            "label_authority": {"class": "source-native", "source": url},
        }
        entries.append(entry)
        buckets[lib.relationship_bucket(path)][path] = [i // 200, i % 200]
        record = {
            "route": path,
            "record_id": r["iri"],
            "name": slug,
            "title": title,
            "record_type": primary,
            "core_role": "concept",
            "publisher": "oak-national-academy",
            "publisher_title": "Oak National Academy",
            "url": url,
            "notes": excerpt or title,
            "source_api_url": url,
            "source_tier": "consultation draft",
            "source_adapter": "Oak curriculum RDF 0.1.0",
            "license_id": "OGL-UK-3.0",
            "license_title": "Open Government Licence v3.0",
            "license_url": "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
            "timestamp": "2026-11-30",
            "quality": {"overall": None},
            "topics": facets.get("subject", []),
            "formats": ["text/markdown", "text/turtle", "application/ld+json"],
            "resource_count": 0,
            "resource_ids": [],
            "tags": [primary, *facets.get("stage", [])],
            "context_note": "England · consultation draft for 2028. Interpret examples and statutory status separately.",
            "search_aliases": [slug],
            "source_citations": r["source"],
        }
        for field in ("subject", "stage", "year", "status", "tier"):
            record[field] = facets.get(field, ["Unspecified"])
            facet_counts[field].update(record[field])
        records.append(record)
    counts = {
        "records": len(records),
        "datasets": len(records),
        "resources": 0,
        "publishers": 1,
        "relationships": json.loads((root / "data/coverage.json").read_bytes())[
            "typed_relationships"
        ],
    }
    facet_rows = {
        k: [{"value": v, "count": n} for v, n in sorted(values.items())]
        for k, values in facet_counts.items()
    }
    metadata = {
        (kind, value)
        for kind, field in (("format", "formats"), ("topic", "topics"), ("tag", "tags"))
        for record in records
        for value in record[field]
    }
    for kind, value in sorted(metadata):
        route = kind + "/" + quote(value, safe="")
        entries.append(
            {
                "route": route,
                "iri": NS + "index.html#metadata-" + route,
                "label": value,
                "language": "en-GB",
                "type": kind,
                "label_authority": {
                    "class": "domain-profile",
                    "source": NS + "domain-profile/profile.yaml",
                },
            }
        )
    facets = put("data/explorer/facets.json", facet_rows)
    entries.append(
        {
            "route": "publisher/oak-national-academy",
            "iri": "https://www.thenational.academy/",
            "label": "Oak National Academy",
            "language": "en-GB",
            "type": "Publisher",
            "label_authority": {
                "class": "source-native",
                "source": "https://github.com/oaknational/national-curriculum-dataset",
            },
        }
    )
    publisher = put(
        "data/explorer/publisher.json",
        [
            {
                "name": "oak-national-academy",
                "title": "Oak National Academy",
                "description": "Publisher of the machine-readable Department for Education consultation draft.",
                "dataset_count": len(records),
                "resource_count": 0,
            }
        ],
    )
    presentation = put(
        "data/explorer/presentation.json",
        {
            "schema": "okf-explorer-presentation.v1",
            "snapshot": snapshot,
            "status": "experimental",
            "defaults": {"facet_mode": "suggested"},
            "facets": [
                {
                    "key": k,
                    "label": v,
                    "order": i,
                    "default_state": "pinned" if i < 2 else "shown",
                }
                for i, (k, v) in enumerate(
                    [
                        ("subject", "Subject"),
                        ("stage", "Key stage"),
                        ("year", "Year group"),
                        ("status", "Source status"),
                        ("tier", "Pupil tier"),
                    ]
                )
            ],
        },
    )
    labels = put(
        "data/explorer/labels.json",
        {
            "schema": "okf-explorer-endpoint-label-index.v1",
            "snapshot": snapshot,
            "default_language": "en-GB",
            "opaque_identifier_patterns": [],
            "entries": entries,
            "counts": {"entries": len(entries)},
        },
    )
    record_paths = [
        put(f"data/explorer/records-{i}.json.gz", items, True)["path"]
        for i, items in enumerate(groups(records, 200))
    ]
    locator = put(
        "data/explorer/record-locator.json",
        {
            "schema": "okf-record-locator-sharded.v1",
            "snapshot": snapshot,
            "algorithm": "fnv1a32-prefix-2",
            "records": len(records),
            "chunk_size": 200,
            "record_chunks": record_paths,
            "buckets": {
                b: put(f"data/explorer/record-locator/{b}.json", v)["path"]
                for b, v in sorted(buckets.items())
            },
            "bucket_count": len(buckets),
        },
    )
    search = lib.build_search(
        records, max_postings_per_token=10000, filter_facets=facet_rows
    )
    search["manifest"]["snapshot"] = snapshot
    for item, content in lib.rendered_search_data_files(search).items():
        put(item.as_posix(), content.encode())
    searchref = put("data/search/manifest.json", search["manifest"])
    searchdocs = [
        r
        for _, part in search["result_doc_chunks"]
        for r in part
        if r["record_type"] == "Subject"
    ]
    overview = put(
        "data/explorer/overview.json",
        {
            "schema": "okf-large-overview.v1",
            "title": "Draft national curriculum in England",
            "generated_at": STAMP,
            "snapshot": snapshot,
            "counts": counts,
            "recent_datasets": searchdocs,
            "facet_previews": facet_rows,
            "notices": [
                "England, source edition 0.1.0. The 2028 curriculum is a consultation draft."
            ],
        },
    )

    rows = []
    for part in sorted((root / "data/linked").glob("*.jsonld.gz")):
        for a in json.loads(gzip.decompress(part.read_bytes()))["@graph"]:
            if "source" not in a:
                continue
            row = {k: v for k, v in a.items() if k not in ("@id", "@type")}
            row.update(
                schema="okf-relationship-runtime-row.v1",
                id=a["@id"],
                assertion_id=a["@id"],
                source=routes[a["source"]],
                target=routes[a["target"]],
                source_iri=a["source"],
                target_iri=a["target"],
                source_route=routes[a["source"]],
                target_route=routes[a["target"]],
                predicate_iri=a["predicate"],
                direction="source-to-target",
                plane=NS + "plane/official",
                lifecycle="active",
                active=True,
            )
            rows.append(row)
    rows.sort(key=lambda x: (x["target"], x["source"], x["predicate"]))
    chunks = []
    incidents = defaultdict(lambda: [set(), set()])
    for i, chunk in enumerate(groups(rows, 400)):
        path = f"data/explorer/official/relationships-{i:03}.json.gz"
        ref = put(path, chunk, True)
        chunks.append(
            {
                **ref,
                "id": NS + path,
                "media_type": "application/json",
                "content_encoding": "gzip",
                "count": len(chunk),
                "records": len(chunk),
            }
        )
        for edge in chunk:
            for end in {edge["source"], edge["target"]}:
                incidents[end][0].add(edge["id"])
                incidents[end][1].add(path)
    locator_rows = defaultdict(list)
    maxima = Counter()
    for route, (ids, paths) in sorted(incidents.items()):
        n, m = len(ids), len(paths)
        maxi = {
            "max_incident_assertions_per_route": n,
            "max_active_incident_assertions_per_route": n,
            "max_chunk_references_per_route": m,
            "max_active_chunk_references_per_route": m,
        }
        maxima |= Counter(maxi)
        commitment = {
            "name": "official",
            "assertions": n,
            "assertion_ids_sha256": digest(json_bytes(sorted(ids)).rstrip(b"\n")),
            "chunks": sorted(paths),
        }
        locator_rows[digest(route.encode())[:2]].append(
            {
                "route": route,
                "chunks": sorted(paths),
                "planes": [commitment],
                "counts": {
                    "planes": 1,
                    "incident_assertions": n,
                    "active_incident_assertions": n,
                    "chunk_references": m,
                    "active_chunk_references": m,
                },
            }
        )
    hash_mode = "sha256-utf8-first-byte-hex"
    materials = []
    totals = Counter()
    template = "data/explorer/incident/bucket-{prefix}.json.gz"
    for b, items in sorted(locator_rows.items()):
        nc = sum(v["counts"]["chunk_references"] for v in items)
        ni = sum(v["counts"]["incident_assertions"] for v in items)
        stats = {
            "routes": len(items),
            "plane_commitments": len(items),
            "chunk_references": nc,
            "incident_assertions": ni,
            "active_incident_assertions": ni,
        }
        ref = put(
            template.replace("{prefix}", b),
            {
                "schema": "okf-rich-relationship-route-locator-bucket.v1",
                "bucket": b,
                "hash_algorithm": hash_mode,
                "generated_at": STAMP,
                "routes": items,
                "counts": stats,
            },
            True,
        )
        materials.append({**ref, "bucket": b, "content_encoding": "gzip", **stats})
        totals.update(stats)
    rl = put(
        "data/explorer/incident/manifest.json",
        {
            "schema": "okf-rich-relationship-route-locator.v1",
            "generated_at": STAMP,
            "hash_algorithm": hash_mode,
            "bucket_path_template": template,
            "buckets": materials,
            "counts": {
                **totals,
                **maxima,
                "buckets": len(materials),
                "plane_chunk_references": totals["chunk_references"],
                "active_plane_chunk_references": totals["chunk_references"],
            },
        },
    )
    runtime = put(
        "data/explorer/runtime.json",
        {
            "@id": NS + "data/explorer/runtime.json",
            "schema": "okf-rich-relationship-runtime-manifest.v1",
            "snapshot": snapshot,
            "generated_at": STAMP,
            "semantic_manifest": "data/manifest.json",
            "assertion_contract": "profiles/bundle-wiki/v1/semantic-assertion.schema.json",
            "row_contract": "profiles/runtime/relationship-runtime-row.schema.json",
            "default_planes": ["official"],
            "route_locator": {
                "path": rl["path"],
                "id": NS + rl["path"],
                "sha256": rl["sha256"],
                "routes": len(incidents),
                "buckets": len(materials),
                **maxima,
            },
            "planes": [
                {
                    "id": NS + "plane/official",
                    "name": "official",
                    "active": True,
                    "lifecycle": "active",
                    "authority_classes": ["official"],
                    "assertions": len(rows),
                    "chunks": chunks,
                }
            ],
            "totals": {
                "active_assertions": len(rows),
                "historical_assertions": 0,
                "rejected_assertions": 0,
                "all_assertions": len(rows),
                "chunks": len(chunks),
            },
            "loading_policy": "Verify the selected route commitment and only fetch its incident chunks.",
        },
    )
    indexes = {
        "overview": overview["path"],
        "search": searchref["path"],
        "facets": facets["path"],
        "endpoint_labels": labels,
        "record_locator": locator["path"],
        "relationship_runtime": runtime,
        "presentation": presentation,
    }
    catalog = put(
        "data/explorer/manifest.json",
        {
            "title": "England draft curriculum",
            "snapshot": snapshot,
            "counts": counts,
            "generated_at": STAMP,
            "indexes": indexes,
            "chunks": {
                "datasets": record_paths,
                "relationships": [],
                "resources": [],
                "publishers": [publisher["path"]],
            },
        },
    )
    descriptor = {
        "schema": "okf-explorer-large-corpus.v1",
        "kind": "okf-large-corpus",
        "version": "0.1.0",
        "okf_version": "0.3",
        "@id": NS + "okf-explorer.json",
        "title": "Draft national curriculum in England (2028)",
        "generated_at": STAMP,
        "snapshot": snapshot,
        "description": "The complete named curriculum graph, including the ontology vocabulary, with sourced, directed relationships.",
        "publisher": "Independent OKF edition",
        "status": "draft",
        "vocabulary": {
            "record_singular": "curriculum record",
            "record_plural": "curriculum records",
        },
        "counts": counts,
        "profile": "https://chris-page-gov.github.io/okf-explorer/profile/bundle-wiki/v2/",
        "entrypoints": {
            "data_manifest": catalog["path"],
            "overview_index": overview["path"],
            "search_manifest": searchref["path"],
            "record_locator": locator["path"],
            "relationship_runtime": runtime,
            "endpoint_labels": labels,
            "presentation": presentation,
            "markdown_index": "bundle/index.md",
            "notes": "llms.txt",
        },
        "entrypoint_integrity": {
            "data_manifest": catalog,
            "overview_index": overview,
            "search_manifest": searchref,
            "record_locator": locator,
        },
    }
    put("okf-explorer.json", descriptor)
    put(
        "validation/explorer-files.json",
        {k: v["sha256"] for k, v in sorted(artifacts.items())},
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--explorer", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    build(args.out, args.explorer)
