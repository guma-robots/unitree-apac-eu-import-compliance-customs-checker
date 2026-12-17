import copy
import json
from pathlib import Path
import tempfile
import unittest

from unitree_import_audit import DEFAULT_DEMO_SHIPMENT, audit_import_compliance
from unitree_import_audit.cli import main as cli_main


class TestImportComplianceAudit(unittest.TestCase):
    def test_01_demo_eu_g1_432wh_warns_only_for_cao_and_custom_tariff(self) -> None:
        report = audit_import_compliance(copy.deepcopy(DEFAULT_DEMO_SHIPMENT))
        self.assertEqual(report.status, "WARN")
        self.assertTrue(report.regional_certs_ok)
        self.assertTrue(report.hazardous_zone_ok)
        self.assertTrue(report.un383_ok)
        self.assertTrue(report.preowned_video_48pt_ok)
        codes = {f.code for f in report.findings}
        self.assertIn("OVER_300WH_CAO_DG_BOOKING", codes)
        self.assertIn("TARIFF_CUSTOM_BROKER_QUOTE_REQUIRED", codes)

    def test_02_sub300wh_with_user_broker_duty_passes_clean(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["battery_wh"] = 295.0
        cfg["duty_rate_mode"] = "user_broker_quote"
        cfg["user_duty_vat_pct"] = 19.0
        report = audit_import_compliance(cfg)
        self.assertEqual(report.status, "PASS")
        self.assertEqual(report.findings, [])

    def test_03_standard_b2_ip67_blocked_in_atex_hazardous_zone(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["platform_variant"] = "b2_ip67"
        cfg["site_zone_class"] = "zone_1"
        r1 = audit_import_compliance(cfg)
        self.assertEqual(r1.status, "REJECT")
        self.assertFalse(r1.hazardous_zone_ok)
        self.assertIn("NON_EX_IP67_IN_HAZARDOUS_ZONE", {f.code for f in r1.findings})

        cfg["platform_variant"] = "b2_ex"
        r2 = audit_import_compliance(cfg)
        self.assertTrue(r2.hazardous_zone_ok)

    def test_04_korea_kc_and_japan_telec_pse_gates(self) -> None:
        cfg_kr = {
            "shipment_id": "kr_check",
            "destination_region": "kr",
            "platform_variant": "go2_edu",
            "certifications": {"kc_emc_radio": False},
            "un383_test_summary": True,
            "msds_current_year": True,
        }
        r_kr = audit_import_compliance(cfg_kr)
        self.assertEqual(r_kr.status, "REJECT")
        self.assertIn("KR_KC_EMC_RADIO_MISSING", {f.code for f in r_kr.findings})

        cfg_jp = {
            "shipment_id": "jp_check",
            "destination_region": "jp",
            "platform_variant": "go2_edu",
            "certifications": {"telec_giteki_rf": True, "pse_charger_adapter": False},
            "un383_test_summary": True,
            "msds_current_year": True,
        }
        r_jp = audit_import_compliance(cfg_jp)
        self.assertEqual(r_jp.status, "REJECT")
        self.assertIn("JP_PSE_CHARGER_MISSING", {f.code for f in r_jp.findings})

    def test_05_singapore_imda_australia_rcm_and_uk_us_gates(self) -> None:
        for reg, key, expected in (
            ("sg", "imda_equip_reg", "SG_IMDA_RF_MISSING"),
            ("au", "rcm_erac_mark", "AU_RCM_MARK_MISSING"),
            ("uk", "ukca_or_ce_doc", "UK_UKCA_CE_DOC_MISSING"),
            ("us", "fcc_part15_rf", "US_FCC_RF_MISSING"),
        ):
            cfg = {
                "shipment_id": f"{reg}_check",
                "destination_region": reg,
                "platform_variant": "go2_edu",
                "certifications": {key: False},
                "un383_test_summary": True,
                "msds_current_year": True,
            }
            rep = audit_import_compliance(cfg)
            self.assertEqual(rep.status, "REJECT")
            self.assertIn(expected, {f.code for f in rep.findings})

    def test_06_eu_missing_eori_warns(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["battery_wh"] = 295.0
        cfg["duty_rate_mode"] = "user_broker_quote"
        cfg["user_duty_vat_pct"] = 20.0
        cfg["certifications"]["eori_ready"] = False
        report = audit_import_compliance(cfg)
        self.assertEqual(report.status, "WARN")
        self.assertIn("EORI_OR_IMPORTER_ID_UNCONFIRMED", {f.code for f in report.findings})

    def test_07_pi965_standalone_soc_above_30pct_rejected(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["battery_shipping_mode"] = "standalone_pi965"
        cfg["battery_soc_pct"] = 42.0
        report = audit_import_compliance(cfg)
        self.assertEqual(report.status, "REJECT")
        self.assertFalse(report.un383_ok)
        self.assertIn("PI965_SOC_ABOVE_30_PCT", {f.code for f in report.findings})

    def test_08_missing_un383_summary_rejected_and_missing_msds_warns(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["un383_test_summary"] = False
        cfg["msds_current_year"] = False
        report = audit_import_compliance(cfg)
        self.assertEqual(report.status, "REJECT")
        codes = {f.code for f in report.findings}
        self.assertIn("MISSING_UN383_SUMMARY", codes)
        self.assertIn("MISSING_CURRENT_YEAR_MSDS", codes)

    def test_09_preowned_missing_48pt_video_or_serial_rejected(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["pre_shipment_48pt_video_ok"] = False
        cfg["serial_match_confirmed"] = False
        report = audit_import_compliance(cfg)
        self.assertEqual(report.status, "REJECT")
        self.assertFalse(report.preowned_video_48pt_ok)
        self.assertIn("MISSING_48PT_PRESHIP_VIDEO_OR_SERIAL", {f.code for f in report.findings})

    def test_10_custom_quote_only_never_fabricates_duty_pct(self) -> None:
        report = audit_import_compliance(copy.deepcopy(DEFAULT_DEMO_SHIPMENT))
        self.assertEqual(report.duty_rate_mode, "custom_quote_only")
        self.assertIsNone(report.user_duty_vat_pct)

    def test_11_nan_soc_or_bad_region_fails_closed(self) -> None:
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["battery_soc_pct"] = float("nan")
        with self.assertRaises(ValueError):
            audit_import_compliance(cfg)

        cfg2 = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg2["destination_region"] = "mars"
        with self.assertRaises(ValueError):
            audit_import_compliance(cfg2)

    def test_12_cli_demo_audit_strict_and_json(self) -> None:
        self.assertEqual(cli_main(["demo", "--json"]), 0)
        self.assertEqual(cli_main(["demo", "--strict"]), 1)
        cfg = copy.deepcopy(DEFAULT_DEMO_SHIPMENT)
        cfg["platform_variant"] = "b2_ip67"
        cfg["site_zone_class"] = "zone_2"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "ex_reject.json"
            p.write_text(json.dumps(cfg), encoding="utf-8")
            self.assertEqual(cli_main(["audit", str(p)]), 1)


if __name__ == "__main__":
    unittest.main()
