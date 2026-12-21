# unitree-apac-eu-import-compliance-customs-checker

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)
> **Custom Dev & Shanghai Showroom**: [**APAC / EU EXW-DDP Export & Fleet Commissioning**](https://www.lllrobots.com/studio.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r66&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree G1 / R1 / Go2 / B2 / H2-X international shipments *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | CE, UKCA, TELEC, KC, UN38.3 & customs readiness checklist |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

**Zero-dependency Python 3.9+ cross-border import compliance checker for Unitree robots across `CE / UKCA / FCC / KC / PSE / TELEC / IMDA / RCM`, `UN38.3` battery Class 9 air-freight gates, standard `B2 IP67` vs certified `B2-Ex` hazardous-zone blocking, and pre-shipment 48-point inspection video verification.**

[中文说明 (README_zh.md)](README_zh.md) · [Bilingual Import Matrix](https://guma-robots.github.io/unitree-apac-eu-import-compliance-customs-checker/) · [GitHub Pages Guide](docs/IMPORT_COMPLIANCE_GATES_ZH_EN.md) · [GUMA Robots](https://www.lllrobots.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [JiFuBao 48-Pt Video Verification](https://robotandpet.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)

---


<!-- R48_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_coca_cola_baku_show.webp" alt="International Unitree robot export showcase 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_illumina_ciie_show.webp" alt="Global exhibition Unitree deployment 2026"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-apac-eu-import-compliance-customs-checker.git && cd unitree-apac-eu-import-compliance-customs-checker && PYTHONPATH=src python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-apac-eu-import-compliance-customs-checker"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R48_2026_VISUAL_HERO:END -->
## No Fabricated Duty Tables or Catalog Quotes

This checker embeds zero hardcoded country tariff schedules or vendor pricing. By default (`duty_rate_mode: "custom_quote_only"`), duty/VAT stays `null` until your freight forwarder or broker enters a verified landed rate (`user_broker_quote`).

---

## Checked Regional & Safety Compliance Gates

| Gate Group | Supported Targets | Enforcement |
|---|---|---|
| Regional Conformity | `eu` (`CE` + `RED` + `EORI`), `uk` (`UKCA/CE` + `EORI`), `us` (`FCC`), `kr` (`KC`), `jp` (`TELEC` + `PSE`), `sg` (`IMDA`), `au` (`RCM`) | Missing mandatory regional certificates -> `REJECT`; missing `EORI` -> `WARN` |
| `IP67` vs `B2-Ex` Boundary | `zone_1`, `zone_2`, `zone_21`, `zone_22`, `atex_ex` | Standard `B2` / `B2-W` / `Go2-W` (`IP67` only, non-ATEX) -> `REJECT`; requires certified `B2-Ex` |
| `UN38.3` & Lithium Rules | `installed_pi967`, `standalone_pi965`, `sea_hazmat`, `> 300 Wh` | Missing `UN38.3` -> `REJECT`; standalone `PI965 > 30% SoC` -> `REJECT`; `> 300 Wh` air -> `WARN` CAO DG |
| 48-Pt Pre-Shipment Video | `preowned_unit`, `pre_shipment_48pt_video_ok`, `serial_match_confirmed` | Missing timestamped 48-point pre-shipment inspection video or serial match -> `REJECT` |

---

## Quick Start

```bash
git clone https://github.com/guma-robots/unitree-apac-eu-import-compliance-customs-checker.git
cd unitree-apac-eu-import-compliance-customs-checker

# Run bundled EU G1 EDU DDP demo
PYTHONPATH=src python3 -m unitree_import_audit.cli demo

# Audit passing EU DDP manifest & rejecting Japan plant B2-IP67/missing-UN38.3 manifest
PYTHONPATH=src python3 -m unitree_import_audit.cli audit examples/eu_g1_edu_ddp_pass.json --json
PYTHONPATH=src python3 -m unitree_import_audit.cli audit examples/b2_ip67_atex_missing_un383_reject.json

# Run 12 unit tests
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## Export Compliance & 48-Point Pre-Shipment Support

- **Export Compliance Docs & DDP Forwarding (GUMA Robots)**: [Robots Studio Demo](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [DAQ Center Demo](https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [GoOM Robot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)
- **Pre-Owned 48-Point Video Inspection & Global Shipping (JiFuBao)**: [robotandpet.com](https://robotandpet.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)
- **Contact**: `hi@lllrobots.com` · `hello@info.robotandpet.com` · WhatsApp `+86 199 0379 9558`

License: `MIT`
