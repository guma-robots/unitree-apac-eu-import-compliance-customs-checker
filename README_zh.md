# unitree-apac-eu-import-compliance-customs-checker

**零依赖 Python 3.9+ 宇树机器人亚太/欧美跨境清关与合规核验 CLI：覆盖 `CE / UKCA / FCC / KC / PSE / TELEC / IMDA / RCM`、`UN38.3` 电池空运分级、标准 `B2 IP67` 与 `B2-Ex` 防爆准入拦截，以及机复宝 48 项发前视频验机。**

[English README](README.md) · [中英对照清关规则](https://guma-robots.github.io/unitree-apac-eu-import-compliance-customs-checker/) · [GitHub Pages 文档](docs/IMPORT_COMPLIANCE_GATES_ZH_EN.md) · [鼓马机器人官网](https://www.lllrobots.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [机复宝二手 48 项发前验机](https://robotandpet.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)

---

## 不虚构关税率与目录价原则

本工具不在代码里写死各国动态关税率或虚构报价。默认 `duty_rate_mode: "custom_quote_only"` 保留待清关行核价（`null`），只有用户主动传入形式发票税率（`user_broker_quote`）时才记录数值。

---

## 核心合规核验门禁

1. **7 大区域无线与电气准入**：自动对照 `eu`（`CE Machinery` + `CE RED` + `EORI`）、`uk`（`UKCA/CE` + `EORI`）、`us`（`FCC`）、`kr`（`KC`）、`jp`（`TELEC/Giteki` + 充电器 `PSE`）、`sg`（`IMDA`）、`au`（`RCM`）缺失即 `REJECT`。
2. **标准 `B2 IP67` 与 `B2-Ex` 防爆红线**：化工/油气 `zone_1 / zone_2 / zone_21 / zone_22 / atex_ex` 场景若误配仅具 `IP67` 防护的标准 `B2 / B2-W / Go2-W`，直接 `REJECT` 并提示须单独走认证 `B2-Ex`。
3. **`UN38.3` 电池与 `PI965 <= 30% SoC` 门禁**：缺 `UN38.3` 检测报告或单包 `PI965` 电量超过 `30%` 直接拒运；`> 300 Wh` 提示 Class 9 仅限货机（`CAO`）订舱。
4. **二手 48 项发前视频与机身序列号核对**：`preowned_unit=True` 时必须完成机复宝 48 项视频验机与机身码核对后方可放行发货。

---

## 快速使用

```bash
git clone https://github.com/guma-robots/unitree-apac-eu-import-compliance-customs-checker.git
cd unitree-apac-eu-import-compliance-customs-checker

# 运行内置欧盟 G1 EDU DDP 演示
PYTHONPATH=src python3 -m unitree_import_audit.cli demo

# 核验欧盟 DDP 通过样例与日本防爆缺证拒收样例
PYTHONPATH=src python3 -m unitree_import_audit.cli audit examples/eu_g1_edu_ddp_pass.json --json
PYTHONPATH=src python3 -m unitree_import_audit.cli audit examples/b2_ip67_atex_missing_un383_reject.json

# 运行 12 项单元测试
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## 出口清关文件与 48 项发前视频验机

- **鼓马机器人（GUMA Robots）出口认证与 DDP 清关支持**：[Robots Studio](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [DAQ Center](https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker) · [GoOM Robot](https://goomrobot.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)
- **机复宝（JiFuBao）48 项发前视频验机与全球二手整机交付**：[robotandpet.com](https://robotandpet.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-apac-eu-import-compliance-customs-checker)
- **联系渠道**：`hi@lllrobots.com` · `hello@info.robotandpet.com` · WhatsApp `+86 199 0379 9558`

开源协议：`MIT`
