"""Extract RDFa from TEI XML and save the RDF graph as Turtle."""

import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter

from pyRdfa import pyRdfa
from pyRdfa.options import Options
from rdflib import Graph, Namespace
from rdflib.namespace import DCTERMS, RDF


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path,
                        default=root / "data/XML/CH_rdfa.xml")
    parser.add_argument("output", nargs="?", type=Path,
                        default=root / "output/CH_rdf.ttl")
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("The input and output must be different files.")

    started = perf_counter()
    temporary = None
    try:
        print(f"[1/3] Extracting RDFa from {args.input}", flush=True)
        diagnostics = Graph()
        processor = pyRdfa(options=Options(output_processor_graph=True),
                           media_type="application/xml")
        with args.input.open("rb") as source:
            graph = processor.graph_from_source(source, pgraph=diagnostics)
        rdfa = Namespace("http://www.w3.org/ns/rdfa#")
        if processor.http_status != 200 or (None, RDF.type, rdfa.Error) in diagnostics:
            messages = list(diagnostics.objects(None, DCTERMS.description))
            raise ValueError("; ".join(map(str, messages)) or "RDFa extraction failed.")
        if not graph:
            raise ValueError("No RDF triples found. Supply the RDFa XML file.")
        warnings = list(diagnostics.subjects(RDF.type, rdfa.Warning))
        if warnings:
            print(f"RDFa warnings: {len(warnings):,}", flush=True)
            for warning in warnings[:5]:
                print("Warning:", diagnostics.value(warning, DCTERMS.description))

        print(f"[2/3] Writing {len(graph):,} RDF triples as Turtle", flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=args.output.parent, suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
        graph.serialize(destination=str(temporary), format="turtle", encoding="utf-8")
        temporary.replace(args.output)
        print(f"[3/3] Saved {args.output} ({args.output.stat().st_size / 1048576:.1f} MiB)",
              flush=True)
        print(f"Finished in {perf_counter() - started:.1f} seconds.", flush=True)
    except Exception as error:
        parser.exit(1, f"Error: {error}\n")
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
