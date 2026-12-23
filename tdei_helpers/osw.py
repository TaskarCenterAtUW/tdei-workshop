"""Read, split and measure OpenSidewalks (OSW) zip files."""
import json
import zipfile
from collections import Counter


def _member(archive, kind):
    """Find a file such as "area.edges.geojson" in an OSW zip."""
    names = [n for n in archive.namelist()
             if n.lower().endswith(f"{kind}.geojson") and not n.startswith("__MACOSX")]
    if not names:
        raise ValueError(f"No {kind} file found in {archive.filename}. Is it an OSW zip file?")
    return names[0]


def read_osw(path, kind="edges"):
    """Return one part of an OSW zip ("edges", "nodes" or "points") as GeoJSON."""
    with zipfile.ZipFile(path) as archive:
        return json.loads(archive.read(_member(archive, kind)))


def extract_ways(source, target, **tags):
    """Copy only the edges with these tags, and the nodes they use, into a new OSW zip.

    Example: extract_ways("area.zip", "sidewalks.zip", highway="footway", footway="sidewalk")
    """
    edges, nodes = read_osw(source, "edges"), read_osw(source, "nodes")
    edges["features"] = [e for e in edges["features"]
                         if all(e["properties"].get(k) == v for k, v in tags.items())]
    if not edges["features"]:
        raise ValueError(f"No edges with {tags} in {source}. Try another area.")
    used = {e["properties"][end] for e in edges["features"] for end in ("_u_id", "_v_id")}
    nodes["features"] = [n for n in nodes["features"] if n["properties"]["_id"] in used]
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("osw.edges.geojson", json.dumps(edges))
        archive.writestr("osw.nodes.geojson", json.dumps(nodes))
    print(f"Saved {target}: {len(edges['features'])} edges")
    return target


def label_pieces(edges):
    """Give every edge the number of the connected piece it belongs to; 1 is the piece with most edges."""
    parent = {}

    def find(node):
        parent.setdefault(node, node)
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    ends = [(e["properties"]["_u_id"], e["properties"]["_v_id"]) for e in edges["features"]]
    for u, v in ends:
        parent[find(u)] = find(v)
    roots = [find(u) for u, _ in ends]
    number = {root: i for i, (root, _) in enumerate(Counter(roots).most_common(), 1)}
    return [number[root] for root in roots]
