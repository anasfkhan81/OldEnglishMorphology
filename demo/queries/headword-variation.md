# Headword variation

:::form

```json params
{
  "endpoints": [
    "https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/output/clark_hall_rdfa_v1.ttl",
    "https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/rdf/chm_ontology.ttl",
    "https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/rdf/clark_hall_strong_verb_morphology_working_model.ttl",
    "https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/rdf/oe_bibl.ttl",
    "https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/rdf/oe_comparison.ttl"
  ],
  "parameters": []
}
```

```sparql
PREFIX ex: <https://example.org/source/>
PREFIX chm: <https://example.org/chm#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX dcterms: <http://purl.org/dc/terms/>

SELECT DISTINCT ?entry ?chHeadword ?aristaHeadword WHERE {
  << ?entry chm:headword ?chHeadword >> dcterms:source ex:ClarkHall .
  << ?entry chm:headword ?aristaHeadword >> dcterms:source ex:Arista .
  FILTER(?chHeadword != ?aristaHeadword)
}
```

:::form