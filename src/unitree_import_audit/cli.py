"""CLI entrypoint for unitree-apac-eu-import-compliance-customs-checker."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import List, Optional

from .checker import DEFAULT_DEMO_SHIPMENT, ImportReport, audit_import_compliance


def _format_report(report: ImportReport) -> str:
    duty_label = (
        "custom_quote_only"
        if report.user_duty_vat_pct is None
        else f"{report.user_duty_vat_pct:.1f}% ({report.duty_rate_mode})"
    )
    lines = [
        f"Unitree Cross-Border Import Compliance Audit [{report.status}]",
        (
            f"  Shipment / Route : {report.shipment_id} | dest={report.destination_region.upper()}"
            f" | {report.incoterm} | variant={report.platform_variant} | duty={duty_label}"
        ),
        (
            f"  Compliance Gates : certs={report.regional_certs_ok} | ex_zone={report.hazardous_zone_ok}"
            f" | un383={report.un383_ok} | preowned_48pt={report.preowned_video_48pt_ok}"
        ),
    ]
    if not report.findings:
        lines.append("  Checks           : ALL IMPORT GATES PASSED (0 warnings, 0 blockers)")
    else:
        for item in report.findings:
            lines.append(f"  [{item.severity:6s}] {item.code}: {item.message}")
            lines.append(f"           Fix: {item.remediation}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="unitree-import-audit",
        description="Zero-dependency Unitree APAC/EU/UK/US import, UN38.3, IP67 vs B2-Ex & 48-pt checker.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd_name in ("demo", "audit"):
        cmd = sub.add_parser(cmd_name)
        if cmd_name == "audit":
            cmd.add_argument("manifest", type=Path, help="Path to JSON shipment compliance manifest")
        cmd.add_argument("--json", action="store_true", help="Emit structured JSON report")
        cmd.add_argument("--strict", action="store_true", help="Exit 1 on WARN as well as REJECT")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        payload = dict(DEFAULT_DEMO_SHIPMENT) if args.command == "demo" else json.loads(args.manifest.read_text(encoding="utf-8"))
        report = audit_import_compliance(payload)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(_format_report(report))

    if report.status == "REJECT":
        return 1
    if args.strict and report.status == "WARN":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
