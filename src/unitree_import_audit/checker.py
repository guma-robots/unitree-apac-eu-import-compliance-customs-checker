"""Pure-Python Unitree APAC/EU/UK/US import compliance, IP67 vs Ex & UN38.3 checker."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Any, Dict, List, Optional


SUPPORTED_REGIONS = {"eu", "uk", "us", "kr", "jp", "sg", "au"}
SUPPORTED_VARIANTS = {"g1_edu", "g1_air", "r1", "go2_edu", "go2_w", "b2_ip67", "b2_w", "b2_ex", "h1_2"}
HAZARDOUS_ZONES = {"zone_1", "zone_2", "zone_21", "zone_22", "atex_ex"}
SAFE_ZONES = {"general_indoor", "general_outdoor", "non_hazardous"}
INCOTERMS = {"EXW", "FOB", "CIF", "DAP", "DDP"}

REGION_REQUIRED_DOCS: Dict[str, List[tuple[str, str, str]]] = {
    "eu": [
        ("ce_machinery_doc", "EU_CE_MACHINERY_MISSING", "CE Machinery Declaration of Conformity is missing for EU import."),
        ("ce_red_radio", "EU_CE_RED_RF_MISSING", "CE RED wireless compliance file is missing for EU customs."),
    ],
    "uk": [
        ("ukca_or_ce_doc", "UK_UKCA_CE_DOC_MISSING", "UKCA (or recognized CE) machinery & RF declaration is missing."),
    ],
    "us": [
        ("fcc_part15_rf", "US_FCC_RF_MISSING", "FCC Part 15 / wireless RF compliance identifier is missing."),
    ],
    "kr": [
        ("kc_emc_radio", "KR_KC_EMC_RADIO_MISSING", "South Korea KC EMC/RF conformity certificate is missing."),
    ],
    "jp": [
        ("telec_giteki_rf", "JP_TELEC_GITEKI_MISSING", "Japan TELEC/Giteki wireless certification is missing."),
        ("pse_charger_adapter", "JP_PSE_CHARGER_MISSING", "Japan PSE certification for AC battery charger/adapter is missing."),
    ],
    "sg": [
        ("imda_equip_reg", "SG_IMDA_RF_MISSING", "Singapore IMDA telecommunication/RF dealer or equipment registration is missing."),
    ],
    "au": [
        ("rcm_erac_mark", "AU_RCM_MARK_MISSING", "Australia/NZ RCM electrical safety & EMC compliance mark is missing."),
    ],
}

DEFAULT_DEMO_SHIPMENT: Dict[str, Any] = {
    "shipment_id": "eu_rotterdam_g1_edu_demo_2026",
    "destination_region": "eu",
    "incoterm": "DDP",
    "platform_variant": "g1_edu",
    "site_zone_class": "general_indoor",
    "duty_rate_mode": "custom_quote_only",
    "user_duty_vat_pct": None,
    "certifications": {
        "ce_machinery_doc": True,
        "ce_red_radio": True,
        "eori_ready": True,
    },
    "battery_shipping_mode": "installed_pi967",
    "battery_wh": 432.0,
    "battery_soc_pct": 28.0,
    "un383_test_summary": True,
    "msds_current_year": True,
    "preowned_unit": True,
    "pre_shipment_48pt_video_ok": True,
    "serial_match_confirmed": True,
}


@dataclass(frozen=True)
class ComplianceFinding:
    """Single deterministic compliance, hazardous-zone, UN38.3, or 48-pt inspection finding."""

    code: str
    severity: str
    message: str
    remediation: str


@dataclass(frozen=True)
class ImportReport:
    """Structured cross-border import readiness verdict (no fabricated tariff tables)."""

    shipment_id: str
    destination_region: str
    platform_variant: str
    incoterm: str
    status: str
    duty_rate_mode: str
    user_duty_vat_pct: Optional[float]
    hazardous_zone_ok: bool
    un383_ok: bool
    regional_certs_ok: bool
    preowned_video_48pt_ok: bool
    findings: List[ComplianceFinding]

    def to_dict(self) -> Dict[str, Any]:
        payload = asdict(self)
        payload["findings"] = [asdict(item) for item in self.findings]
        return payload


def _finite_number(value: Any, name: str, allow_zero: bool = True) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    num = float(value)
    if not math.isfinite(num):
        raise ValueError(f"{name} must be finite (got {value!r})")
    if allow_zero and num < 0.0:
        raise ValueError(f"{name} must be >= 0")
    if not allow_zero and num <= 0.0:
        raise ValueError(f"{name} must be > 0")
    return num


def audit_import_compliance(manifest: Dict[str, Any]) -> ImportReport:
    """Audit cross-border Unitree robot import readiness without fabricating tariffs."""
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")

    shipment_id = str(manifest.get("shipment_id") or "unnamed_shipment").strip()
    region = str(manifest.get("destination_region") or "").strip().lower()
    variant = str(manifest.get("platform_variant") or "").strip().lower()
    incoterm = str(manifest.get("incoterm") or "DDP").strip().upper()
    zone = str(manifest.get("site_zone_class") or "general_indoor").strip().lower()

    if region not in SUPPORTED_REGIONS:
        raise ValueError(f"unsupported destination_region {region!r}; expected {sorted(SUPPORTED_REGIONS)}")
    if variant not in SUPPORTED_VARIANTS:
        raise ValueError(f"unsupported platform_variant {variant!r}; expected {sorted(SUPPORTED_VARIANTS)}")
    if incoterm not in INCOTERMS:
        raise ValueError(f"unsupported incoterm {incoterm!r}; expected {sorted(INCOTERMS)}")
    if zone not in HAZARDOUS_ZONES and zone not in SAFE_ZONES:
        raise ValueError(f"unsupported site_zone_class {zone!r}")

    duty_mode = str(manifest.get("duty_rate_mode") or "custom_quote_only").strip().lower()
    if duty_mode not in {"custom_quote_only", "user_broker_quote"}:
        raise ValueError("duty_rate_mode must be 'custom_quote_only' or 'user_broker_quote'")

    duty_raw = manifest.get("user_duty_vat_pct")
    duty_pct: Optional[float] = None
    if duty_mode == "user_broker_quote":
        if duty_raw is None:
            raise ValueError("user_duty_vat_pct is required when duty_rate_mode='user_broker_quote'")
        duty_pct = _finite_number(duty_raw, "user_duty_vat_pct")
        if duty_pct > 100.0:
            raise ValueError("user_duty_vat_pct must be <= 100")
    elif duty_raw is not None:
        duty_pct = _finite_number(duty_raw, "user_duty_vat_pct")

    certs = manifest.get("certifications") or {}
    if not isinstance(certs, dict):
        raise ValueError("certifications must be an object")

    findings: List[ComplianceFinding] = []

    # 1. Hazardous zone IP67 vs B2-Ex guard
    hazardous_ok = True
    if zone in HAZARDOUS_ZONES and variant != "b2_ex":
        hazardous_ok = False
        findings.append(
            ComplianceFinding(
                code="NON_EX_IP67_IN_HAZARDOUS_ZONE",
                severity="REJECT",
                message=(
                    f"Variant '{variant}' carries IP67 ingress protection only (NOT ATEX/IECEx) "
                    f"and cannot enter hazardous zone '{zone}'."
                ),
                remediation="Specify certified B2-Ex for Ex/ATEX Zone 1/2 deployments or restrict mission to non-hazardous zones.",
            )
        )

    # 2. Regional certification parity
    regional_ok = True
    for key, code, msg in REGION_REQUIRED_DOCS[region]:
        if not bool(certs.get(key, False)):
            regional_ok = False
            findings.append(
                ComplianceFinding(
                    code=code,
                    severity="REJECT",
                    message=msg,
                    remediation=f"Confirm '{key}' compliance pack from GUMA Robots / broker before export booking.",
                )
            )

    if region in {"eu", "uk"} and not bool(certs.get("eori_ready", False)):
        findings.append(
            ComplianceFinding(
                code="EORI_OR_IMPORTER_ID_UNCONFIRMED",
                severity="WARN",
                message=f"Importer EORI number is unconfirmed for {region.upper()} customs clearance.",
                remediation="Provide consignee EORI or switch to DDP customs-broker clearance.",
            )
        )

    # 3. Battery & UN38.3 air-freight checks
    un383_ok = True
    ship_mode = str(manifest.get("battery_shipping_mode") or "installed_pi967").strip().lower()
    if ship_mode not in {"installed_pi967", "standalone_pi965", "sea_hazmat"}:
        raise ValueError("battery_shipping_mode must be 'installed_pi967', 'standalone_pi965', or 'sea_hazmat'")

    wh = _finite_number(manifest.get("battery_wh", 295.0), "battery_wh", allow_zero=False)
    soc = _finite_number(manifest.get("battery_soc_pct", 28.0), "battery_soc_pct")
    if soc > 100.0:
        raise ValueError("battery_soc_pct must be <= 100")

    if not bool(manifest.get("un383_test_summary", False)):
        un383_ok = False
        findings.append(
            ComplianceFinding(
                code="MISSING_UN383_SUMMARY",
                severity="REJECT",
                message="UN38.3 test summary is missing; Class 9 lithium pack cannot clear air/ocean DG check.",
                remediation="Attach current UN38.3 test report & packing certificate matching pack serial/model.",
            )
        )

    if not bool(manifest.get("msds_current_year", False)):
        findings.append(
            ComplianceFinding(
                code="MISSING_CURRENT_YEAR_MSDS",
                severity="WARN",
                message="Current-year MSDS sheet is missing; forwarder may hold booking at port.",
                remediation="Include current-year DGM/MSDS transport document with shipping invoice.",
            )
        )

    if ship_mode == "standalone_pi965" and soc > 30.0:
        un383_ok = False
        findings.append(
            ComplianceFinding(
                code="PI965_SOC_ABOVE_30_PCT",
                severity="REJECT",
                message=f"Standalone UN3480 PI965 shipment SoC {soc:.1f}% exceeds mandatory 30.0% ceiling.",
                remediation="Discharge spare packs to 25-30% SoC prior to crating and DG handover.",
            )
        )

    if wh > 300.0 and ship_mode != "sea_hazmat":
        findings.append(
            ComplianceFinding(
                code="OVER_300WH_CAO_DG_BOOKING",
                severity="WARN",
                message=f"Battery pack at {wh:.0f} Wh (>300 Wh) requires Class 9 Cargo Aircraft Only (CAO) clearance.",
                remediation="Book via qualified DG air forwarder or DDP channel with Special Provision documentation.",
            )
        )

    # 4. Pre-owned 48-point pre-shipment video check
    preowned = bool(manifest.get("preowned_unit", False))
    video_48 = bool(manifest.get("pre_shipment_48pt_video_ok", False))
    serial_ok = bool(manifest.get("serial_match_confirmed", False))
    preowned_ok = True
    if preowned:
        if not video_48 or not serial_ok:
            preowned_ok = False
            findings.append(
                ComplianceFinding(
                    code="MISSING_48PT_PRESHIP_VIDEO_OR_SERIAL",
                    severity="REJECT",
                    message="Pre-owned export is missing 48-point pre-shipment inspection video or serial match sign-off.",
                    remediation="Complete JiFuBao 48-point timestamped video audit and serial verification before dispatch.",
                )
            )

    if duty_mode == "custom_quote_only":
        findings.append(
            ComplianceFinding(
                code="TARIFF_CUSTOM_BROKER_QUOTE_REQUIRED",
                severity="WARN",
                message="Customs duty & VAT rate left as 'custom_quote_only' (no hardcoded static tariff assumed).",
                remediation="Confirm HS code and landed DDP/CIF duty quote with destination customs broker.",
            )
        )

    severities = {item.severity for item in findings}
    if "REJECT" in severities:
        status = "REJECT"
    elif "WARN" in severities:
        status = "WARN"
    else:
        status = "PASS"

    return ImportReport(
        shipment_id=shipment_id,
        destination_region=region,
        platform_variant=variant,
        incoterm=incoterm,
        status=status,
        duty_rate_mode=duty_mode,
        user_duty_vat_pct=duty_pct,
        hazardous_zone_ok=hazardous_ok,
        un383_ok=un383_ok,
        regional_certs_ok=regional_ok,
        preowned_video_48pt_ok=preowned_ok,
        findings=findings,
    )
