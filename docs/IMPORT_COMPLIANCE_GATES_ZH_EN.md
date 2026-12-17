# Unitree APAC / EU Import Compliance Gates (EN / 中文)

Rules implemented in `unitree_import_audit.checker.audit_import_compliance`:

1. **No Fabricated Customs Tariffs**
   - `duty_rate_mode="custom_quote_only"` keeps `user_duty_vat_pct=null` and issues `TARIFF_CUSTOM_BROKER_QUOTE_REQUIRED` (`WARN`).
   - `duty_rate_mode="user_broker_quote"` accepts explicit user/broker percentages without embedding static country duty tables.

2. **Regional Certificates (`eu` / `uk` / `us` / `kr` / `jp` / `sg` / `au`)**
   - Checks `ce_machinery_doc` & `ce_red_radio` (`eu`), `ukca_or_ce_doc` (`uk`), `fcc_part15_rf` (`us`), `kc_emc_radio` (`kr`), `telec_giteki_rf` & `pse_charger_adapter` (`jp`), `imda_equip_reg` (`sg`), `rcm_erac_mark` (`au`).

3. **Standard IP67 vs Hazardous Zone ATEX/Ex Gate**
   - `site_zone_class` in `{"zone_1", "zone_2", "zone_21", "zone_22", "atex_ex"}` requires `platform_variant == "b2_ex"`. Any non-Ex `IP67` unit fails closed (`NON_EX_IP67_IN_HAZARDOUS_ZONE`, `REJECT`).

4. **UN38.3 & Pre-Shipment 48-Point Video**
   - `un383_test_summary=False` -> `REJECT`; `standalone_pi965` with `battery_soc_pct > 30.0` -> `REJECT`; `battery_wh > 300` air shipment -> `WARN` CAO Class 9 DG booking.
   - `preowned_unit=True` requires both `pre_shipment_48pt_video_ok=True` and `serial_match_confirmed=True`.
