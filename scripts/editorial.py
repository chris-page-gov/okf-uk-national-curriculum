"""Build the independently authored teaching activity and its source-linked walkthrough."""

from html import escape
from urllib.parse import quote

import yaml
from corpus import COMMIT, ID, ROOT, digest, json_bytes
from curriculum import Reader


def build(root=ROOT):
    doc = yaml.safe_load((ROOT / "source/editorial/learning.yamlld").read_bytes())
    resource = doc["@graph"][0]
    reader = Reader(root)
    target = resource["teaches"].removeprefix(str(ID))
    descriptor = reader.read(target)
    group = "contentgroup-ks1-computing-artificial-intelligence-ai-777f4a09"
    source_group = reader.read(group)
    ids = [slug for p, slug in source_group["out"] if p == "includesContentDescriptor"]
    if target not in ids or resource["assesses"] != descriptor["iri"]:
        raise ValueError("Authored exercise has an unresolved target")

    def href(slug):
        return "./?id=" + quote(slug)

    def record(slug):
        r = reader.read(slug)
        return f'<a href="{href(slug)}">{escape(r["title"])}</a>'

    def citation(slug):
        return f'<a href="{escape(reader.read(slug)["source"][0]["resource"], quote=True)}">Pinned source</a>'

    scheme = next(x for p, x in source_group["out"] if p == "isContentGroupOf")
    stage = next(x for p, x in reader.read(scheme)["out"] if p == "coversKeyStage")
    subject = next(x for p, x in reader.read(scheme)["out"] if p == "isSchemeOf")
    example = next(x for p, x in descriptor["out"] if p == "hasExample")

    def status(slug):
        return next(x for p, x in reader.read(slug)["out"] if p == "hasStatutoryStatus")

    example_text = reader.read(example)["fields"][
        "http://purl.org/dc/terms/description"
    ][0]["@value"]
    items = "".join("<li>" + record(s) + "</li>" for s in ids)
    path = [
        f"The scheme {record(scheme)} is a scheme of {record(subject)} and covers {record(stage)}. {citation(scheme)}",
        f"The content group {record(group)} belongs to that scheme and explicitly includes four descriptors. {citation(group)}",
        f"One included descriptor says pupils should be taught to {record(target)}. It carries the term {record(status(target))}. {citation(target)}",
        f"The descriptor points to an example. Its own status is {record(status(example))}. {citation(example)}",
    ]
    body = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>What does the draft say about AI in key stage 1?</title><link rel="stylesheet" href="web/atlas.css"></head><body>
<header><nav class="wrap mast"><a class="brand" href="./">Curriculum atlas</a><a href="https://github.com/chris-page-gov/okf-uk-national-curriculum">Repository</a></nav></header>
<main class="wrap walk"><p class="edition">Worked question · England consultation draft · 0.1.0</p><h1>What does the draft say about AI in key stage 1?</h1>
<p>How could a computing teacher explore misleading AI output with a class? Which parts come from the proposals, and which decisions belong to the teacher?</p>
<h2>Follow the evidence</h2><ol class="path">{"".join("<li>" + step + "</li>" for step in path)}</ol>
<h2>The four proposed statements</h2><ul>{items}</ul>
<p>The publisher illustrates the selected statement with this example.</p><blockquote>{escape(example_text)}</blockquote><p>{citation(example)} · <a href="https://github.com/chris-page-gov/national-curriculum-dataset/tree/{COMMIT}">Source edition</a></p>
<h2 id="activity">{escape(resource["name"])}</h2><p><strong>Independent activity for teacher review.</strong> {escape(resource["description"])}</p>
<p>The source describes the intended understanding. The task, materials and three marks are choices made for this example. A teacher can change the response format and still check the same claim.</p>
<h2>Watch the evidence journey</h2><video controls preload="none" width="960" style="max-width:100%;height:auto" poster="docs/media/atlas.png"><source src="docs/media/curriculum-atlas.webm" type="video/webm"><track kind="captions" src="docs/media/curriculum-atlas.en-GB.vtt" srclang="en-GB" label="English" default></video><p>The captioned 21-second recording shows the atlas search, source record, example, teaching activity and evaluation form.</p>
<h2>Test the boundary</h2><p>Which week of year 1 must a teacher run this activity? The content group names key stage 1 and provides no week of teaching. A client should report insufficient evidence. The proposal gives no basis for judging an individual pupil’s attainment or another UK nation’s requirements.</p>
<p><a href="./?subject=Computing&amp;stage=Key+Stage+1">Explore the complete KS1 computing selection</a> · <a href="examples/ai-at-key-stage-1.yamlld">Inspect the worked YAML-LD graph</a> · <a href="source/editorial/learning.yamlld">Inspect the activity’s declared targets</a></p></main>
<footer><div class="wrap">Contains public sector information licensed under the Open Government Licence v3.0. Independent adaptation of the England consultation draft.</div></footer></body></html>"""
    (root / "walkthrough.html").write_text(body + "\n")
    (root / "examples/learning.jsonld").write_bytes(json_bytes(doc))
    (root / "examples/learning-evidence.json").write_bytes(
        json_bytes(
            {
                "resource": resource["@id"],
                "authoring_status": "independent AI-assisted teaching proposal; practitioner review pending",
                "source": "source/editorial/learning.yamlld",
                "source_sha256": digest(
                    (ROOT / "source/editorial/learning.yamlld").read_bytes()
                ),
                "scope": "Intended targets declared by the activity author. No measured teaching or assessment effect.",
                "source_revision": COMMIT,
                "targets": [
                    {
                        "predicate": "https://schema.org/" + k,
                        "target": resource[k],
                        "source": reader.read(target)["source"],
                    }
                    for k in ("teaches", "assesses")
                ],
            }
        )
    )


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    build(parser.parse_args().out)
