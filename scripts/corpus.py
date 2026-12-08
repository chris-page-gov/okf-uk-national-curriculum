"""Load the pinned curriculum, retaining source identity, language, types and locators."""

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import rdflib
from rdflib import DCTERMS, RDF, RDFS, SKOS, Graph, Namespace, URIRef

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source/upstream"
COMMIT = "bbeadfe17683104f1cefe6bbd226fbb6de5a6870"
EXPLORER = "0e608e350ae6a437ead2977749c9a5b148f8ebe2"
BLOB = f"https://github.com/chris-page-gov/national-curriculum-dataset/blob/{COMMIT}/"
N = Namespace("https://nationalcurriculum.uk/def/natcurric/")
ID = Namespace("https://nationalcurriculum.uk/id/2028/")
NS = "https://chris-page-gov.github.io/okf-uk-national-curriculum/"
OGL = "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
STAMP = "2026-12-08T01:08:00Z"
ATTRIBUTION = "Contains public sector information licensed under the Open Government Licence v3.0."
rdflib.NORMALIZE_LITERALS = False


def json_bytes(value):
    return (
        json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
        + "\n"
    ).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def short(iri):
    return str(iri).rsplit("/", 1)[-1].rsplit("#", 1)[-1]


def words(iri):
    return re.sub("(?<=[a-z])(?=[A-Z])", " ", short(iri)).replace("-", " ").lower()


def key(iri):
    if str(iri).startswith(N):
        return "vocabulary-" + short(iri)
    if str(iri).startswith(ID):
        return short(iri)
    raise ValueError(f"External identifier has no local route: {iri}")


def value(term):
    if isinstance(term, URIRef):
        return {"@id": str(term)}
    item = {"@value": str(term)}
    if term.language:
        item["@language"] = term.language
    elif term.datatype:
        item["@type"] = str(term.datatype)
    return item


def subject_lines(path):
    """Upstream Turtle places each subject at the start of a line."""
    lines = path.read_text().splitlines()
    starts = {}
    for number, line in enumerate(lines, 1):
        if line.startswith(("nat:", "natcurric:")):
            prefix, local = line.split(":", 1)
            if re.fullmatch(r"[\w-]+", local):
                starts[str((N if prefix == "natcurric" else ID)[local])] = number
    return starts


class Corpus:
    def __init__(self):
        self.graph = Graph()
        self.origins = defaultdict(list)
        self.files = {}
        self.citations = {}
        self.triple_files = defaultdict(list)
        self.per_file = {}
        for path in sorted(SOURCE.rglob("*.ttl")):
            name = path.relative_to(SOURCE).as_posix()
            graph = Graph().parse(path, format="turtle")
            self.per_file[name] = len(graph)
            sha = digest(path.read_bytes())
            self.files[name] = sha
            self.graph += graph
            for triple in graph:
                self.triple_files[triple].append(name)
            for iri, line in subject_lines(path).items():
                self.origins[URIRef(iri)].append(name)
                self.citations[(URIRef(iri), name)] = BLOB + name + f"#L{line}"
        self.entities = {
            s for s in self.origins if any(self.graph.objects(s, RDF.type))
        }
        self.by_key = {key(s): s for s in self.entities}
        if len(self.entities) != len(self.by_key):
            raise ValueError("Identifier collision")
        self.types = {
            s: sorted(short(t) for t in self.graph.objects(s, RDF.type))
            for s in self.entities
        }
        self.titles = {s: self.title(s) for s in self.entities}
        self.facets = self.classify()

    def title(self, s):
        for p in (
            SKOS.prefLabel,
            RDFS.label,
            DCTERMS.description,
            SKOS.definition,
            RDFS.comment,
        ):
            values = sorted(
                self.graph.objects(s, p), key=lambda v: (v.language != "en", str(v))
            )
            if values:
                return str(values[0])
        return words(s)

    def cite(self, s):
        return self.citations[s, self.origins[s][0]]

    def outgoing(self, s):
        return sorted(
            self.graph.predicate_objects(s), key=lambda row: (str(row[0]), row[1].n3())
        )

    def classify(self):
        """Follow explicit placements, propagating only through listed evidence paths."""
        g = self.graph
        facets = {s: defaultdict(set) for s in self.entities}

        def attach(s, field, values):
            if s in facets:
                facets[s][field].update(
                    self.titles[v] for v in values if v in self.entities
                )

        def carry(parent, child):
            if parent in facets and child in facets:
                for field in ("subject", "stage", "year"):
                    facets[child][field].update(facets[parent][field])

        for s in self.entities:
            if (s, RDF.type, N.Subject) in g:
                attach(s, "subject", [s])
            if (s, RDF.type, N.KeyStage) in g:
                attach(s, "stage", [s])
            if (s, RDF.type, N.YearGroup) in g:
                attach(s, "year", [s])
                attach(s, "stage", g.objects(s, N.isYearGroupOf))
            attach(s, "status", g.objects(s, N.hasStatutoryStatus))
            attach(s, "tier", g.objects(s, N.hasPupilTier))
        for scheme in g.subjects(RDF.type, N.Scheme):
            attach(scheme, "subject", g.objects(scheme, N.isSchemeOf))
            attach(scheme, "stage", g.objects(scheme, N.coversKeyStage))
        for group in g.subjects(RDF.type, N.ContentGroup):
            for scheme in g.objects(group, N.isContentGroupOf):
                carry(scheme, group)
            attach(group, "year", g.objects(group, N.coversYearGroup))
            for pred in (N.includesContentDescriptor, N.includesStrandOrSubStrand):
                for child in g.objects(group, pred):
                    carry(group, child)
        for pred in (
            N.coversStrand,
            N.coversDiscipline,
            N.hasAim,
            N.hasGlossary,
            N.hasSubjectPracticeGroup,
            N.hasSubjectPractice,
            N.hasSubjectPracticeStatement,
        ):
            for parent, child in g.subject_objects(pred):
                carry(parent, child)
        for term, scheme in g.subject_objects(SKOS.inScheme):
            if (scheme, RDF.type, N.Glossary) in g:
                carry(scheme, term)
        for parent in g.subjects(RDF.type, N.ContentDescriptor):
            for child in g.objects(parent, SKOS.narrower):
                carry(parent, child)
        for pred in (
            N.hasSupportingGuidance,
            N.hasExample,
            N.hasContentSelectionGuidance,
        ):
            for parent, child in g.subject_objects(pred):
                carry(parent, child)
        return {s: {k: sorted(v) for k, v in f.items() if v} for s, f in facets.items()}
