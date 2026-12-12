#!/usr/bin/env python3
"""Validate references and anonymisation in data/topology.json."""

from __future__ import annotations

import ipaddress
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOPOLOGY = ROOT / "data" / "topology.json"
ALLOWED_NETWORKS = [
    ipaddress.ip_network("10.40.0.0/16"),
    ipaddress.ip_network("172.20.0.0/16"),
]


def main() -> int:
    data = json.loads(TOPOLOGY.read_text(encoding="utf-8"))
    errors: list[str] = []

    layer_ids = {layer["id"] for layer in data["layers"]}
    vlan_ids = {vlan["id"] for vlan in data["vlans"]}
    node_ids = [node["id"] for node in data["nodes"]]

    if len(node_ids) != len(set(node_ids)):
        errors.append("Node IDs must be unique.")
    if len(vlan_ids) != len(data["vlans"]):
        errors.append("VLAN IDs must be unique.")

    for node in data["nodes"]:
        if node["layer"] not in layer_ids:
            errors.append(f"Node {node['id']} references unknown layer {node['layer']}.")
        unknown_vlans = set(node["vlans"]) - vlan_ids
        if unknown_vlans:
            errors.append(f"Node {node['id']} references unknown VLANs {sorted(unknown_vlans)}.")

        address = node.get("managementAddress")
        if address:
            interface = ipaddress.ip_interface(address)
            if not any(interface.ip in network for network in ALLOWED_NETWORKS):
                errors.append(
                    f"Node {node['id']} address {address} is outside the anonymised ranges."
                )

    known_nodes = set(node_ids)
    for link in data["links"]:
        for endpoint in ("source", "target"):
            if link[endpoint] not in known_nodes:
                errors.append(f"Link {link['id']} references unknown node {link[endpoint]}.")
        unknown_vlans = set(link["vlans"]) - vlan_ids
        if unknown_vlans:
            errors.append(f"Link {link['id']} references unknown VLANs {sorted(unknown_vlans)}.")

    if errors:
        print("Topology validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Topology valid: {len(data['nodes'])} nodes, "
        f"{len(data['links'])} links, {len(data['vlans'])} VLANs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
