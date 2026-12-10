from pathlib import Path
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]

g = Graph()

g.parse(
    str(ROOT / "rdf/chm_ontology.ttl"),
    format="turtle"
)

g.parse(
    str(ROOT / "output/lacan.ttl"),
    format="turtle"
)

print(f"Loaded {len(g)} triples")

query = """
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX chm: <https://example.org/chm#>

SELECT DISTINCT ?lemma ?class
WHERE {
    ?verb rdf:type ?class ;
          ontolex:canonicalForm/ontolex:writtenRep ?lemma .

    ?class rdfs:subClassOf* chm:StrongVerbVII .
}
ORDER BY ?class ?lemma
"""

print("\nClass VII verbs (including subclasses):")


for row in g.query(query):
    print(f"{row.lemma} — {row['class']}")