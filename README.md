# Hotel Network Segmentation & Infrastructure Design

A technical case study of a segmented hotel network developed while working as **Assistant IT Manager at a hotel** (Apr 2022–Dec 2023).

The design provides logically isolated connectivity for guest Wi-Fi, staff/office systems, IP voice, CCTV, and point-of-sale services over shared switching infrastructure.

![Hotel network topology](assets/topology.svg)

> **Anonymisation note:** All IP addresses in this repository are anonymised examples and do not represent the production network.

## Highlights

- Separate ISP paths for guest internet and staff/office connectivity
- MikroTik router as the guest gateway and Wi-Fi edge
- Cisco ASA firewall protecting the staff/office boundary
- MTN SIP trunk delivered into a Grandstream UCM6204 IP PBX
- Avaya room/lobby voice endpoints
- Core and access switching with **802.1Q tagged trunks**
- UniFi room access points and centralised wireless management
- Service-specific VLANs and broadcast domains
- Logical isolation for guest, voice, CCTV, and POS traffic

## Architecture

| Layer | Components | Purpose |
| --- | --- | --- |
| WAN / External | Guest ISP, MTN SIP trunk, staff/office ISP | Separate external service paths |
| Gateways & Firewalls | MikroTik, Grandstream UCM6204, Cisco ASA | Guest edge, voice platform, and office security boundary |
| Core & Distribution | core1, staff MDU, core2, UniFi Controller | 802.1Q trunking and centralised management |
| Access & Endpoints | Room APs, phones, office LANs, CCTV, POS | Hotel services and user endpoints |

## VLAN design

| VLAN | Name | Service |
| ---: | --- | --- |
| 101 | Hotel-Guest WiFi | Guest wireless connectivity |
| 102 | Hotel Voice | SIP trunk, IP PBX, and telephony |
| 103 | Hotel CCTV | Surveillance traffic |
| 104 | Ascott POS Network | Ascott point-of-sale traffic |
| 105 | Hotel POS | Hotel point-of-sale traffic |

Each service sits in its own broadcast domain. Tagged trunks carry VLANs 101–105 across core switching, room uplinks, and access points, while service-specific port profiles control endpoint access.

## JSON topology model

The complete topology is represented as structured JSON in [`data/topology.json`](data/topology.json). It includes:

- Project metadata and anonymisation status
- Architecture layers
- VLAN definitions and colours
- Network nodes and management addresses
- Links between nodes
- Design principles
- Project outcomes

Example:

```json
{
  "id": "core1-to-core2",
  "source": "core1",
  "target": "core2",
  "type": "trunk",
  "vlans": [101, 102, 103, 104, 105],
  "label": "Trunk — VLANs 101–105"
}
```

A JSON Schema is available at [`schemas/topology.schema.json`](schemas/topology.schema.json).

## Interactive visualisation

Open [`docs/index.html`](docs/index.html) to explore the topology visually and filter nodes by VLAN. The page reads the same JSON model used by the repository documentation.

## Validate the topology

Run the included validator to check node/link references, VLAN references, and anonymised addressing ranges:

```bash
python3 scripts/validate_topology.py
```

Expected output:

```text
Topology valid: 16 nodes, 14 links, 5 VLANs.
```

## Design principles

- Separate guest and staff/office internet paths.
- Place each hotel service in its own VLAN and broadcast domain.
- Carry service VLANs across shared infrastructure using 802.1Q tagged trunks.
- Apply service-specific port profiles at room and endpoint uplinks.
- Protect operational systems from guest traffic through logical segmentation and edge controls.
- Keep voice, CCTV, and POS traffic isolated for security and troubleshooting.

## Outcomes

- Improved isolation between guest connectivity and operational hotel systems.
- Simplified troubleshooting by service and VLAN.
- Scalable structure for additional rooms, access points, phones, cameras, and POS endpoints.
- Clearer management of wireless, voice, surveillance, and payment-related services.

## Technologies

`MikroTik` · `Cisco ASA` · `UniFi` · `Grandstream UCM6204` · `Avaya` · `SIP Trunking` · `VLAN` · `802.1Q` · `Network Segmentation` · `Hotel IT`

## Author

**Emmanuel Oscar Sowah Jnr**  
Cloud / Infrastructure Engineer & System Administrator
