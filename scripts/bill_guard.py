#!/usr/bin/env python3
"""Family Bill Guard (family-bill-guard) CLI — Zero-dependency Python 3 stdlib engine.

Commands:
  build       Generate a customized pure-offline single-file HTML bill auditor
              from built-in template without ever touching user's real bills.
  verify      Verify a generated HTML file has zero external CDN/network links
              and intact configuration.
  pack-skill  Build a strictly 2-level WorkBuddy Open Platform compliant ZIP.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_HTML = SKILL_ROOT / "assets" / "家庭钱袋子大体检_断网趣味版.html"
CONFIG_RE = re.compile(
    r"(/\*__BILL_GUARD_CONFIG__\*/)(.*?)(/\*__BILL_GUARD_CONFIG_END__\*/)",
    re.DOTALL,
)

PRESETS: dict[str, dict] = {
    "family": {
        "title": "家庭钱袋子可视化大体检",
        "subtitle": "不用看密密麻麻文字：桑基流向 + 双轴走势 + 气泡象限坐标 + 24h 雷达钟 + 动态图标表，一眼看穿续费小偷",
        "posterTitle": "2026 家庭钱袋子体检海报",
        "anchorIcon": "🍲",
        "anchorName": "家庭大火锅",
        "anchorShortName": "火锅",
        "anchorUnit": "顿",
        "anchorPrice": 200,
        "leakAnchorName": "周末短途游",
        "leakAnchorUnit": "趟",
        "leakAnchorPrice": 3500,
        "extraFakeKeywords": [],
        "extraUtilityKeywords": ["固定房租"],
        "lateNightStartHour": 22,
    },
    "solo": {
        "title": "独居上班族钱袋子可视化体检",
        "subtitle": "拔网线双击即用：自动退回公司报销垫付和花呗还款，抓出续费会员与深夜外卖咖啡黑洞",
        "posterTitle": "2026 上班族钱袋子体检海报",
        "anchorIcon": "☕",
        "anchorName": "日常手冲咖啡",
        "anchorShortName": "咖啡",
        "anchorUnit": "杯",
        "anchorPrice": 30,
        "leakAnchorName": "周末短途游",
        "leakAnchorUnit": "趟",
        "leakAnchorPrice": 2500,
        "extraFakeKeywords": ["公司报销", "报销垫付", "代付", "AA收款"],
        "extraUtilityKeywords": ["房租", "地铁通勤", "通勤月卡", "公交卡"],
        "lateNightStartHour": 22,
    },
    "parents": {
        "title": "帮父母排查手机乱扣费体检台",
        "subtitle": "大字图示不用啃文字：剔除儿女生活费和定期转存，专门揪出悄悄扣钱的短剧、网盘与会员小偷",
        "posterTitle": "2026 父母手机防乱扣费体检单",
        "anchorIcon": "🥬",
        "anchorName": "菜场买菜钱",
        "anchorShortName": "买菜钱",
        "anchorUnit": "趟",
        "anchorPrice": 100,
        "leakAnchorName": "体检套餐",
        "leakAnchorUnit": "次",
        "leakAnchorPrice": 1500,
        "extraFakeKeywords": ["儿女转生活费", "生活费", "定期存款", "医保退费", "退休金"],
        "extraUtilityKeywords": ["电视宽带", "有线电视", "老人机话费", "固话"],
        "lateNightStartHour": 21,
    },
}


def _split_csv_list(raw: str | None) -> list[str]:
    if not raw:
        return []
    parts = re.split(r"[,，、;；\s]+", raw.strip())
    return [p.strip() for p in parts if p.strip()]


def cmd_build(args: argparse.Namespace) -> int:
    if not TEMPLATE_HTML.is_file():
        print(json.dumps({"ok": False, "error": f"Template missing: {TEMPLATE_HTML}"}, ensure_ascii=False))
        return 1

    preset_key = (args.preset or "family").strip().lower()
    preset_alias = {
        "三口之家": "family",
        "家庭": "family",
        "独居": "solo",
        "上班族": "solo",
        "父母": "parents",
        "长辈": "parents",
    }
    preset_key = preset_alias.get(preset_key, preset_key)
    if preset_key not in PRESETS:
        print(json.dumps({"ok": False, "error": f"Unknown preset: {args.preset}. Use family/solo/parents."}, ensure_ascii=False))
        return 1

    cfg = dict(PRESETS[preset_key])
    cfg["extraFakeKeywords"] = list(cfg["extraFakeKeywords"])
    cfg["extraUtilityKeywords"] = list(cfg["extraUtilityKeywords"])

    if args.title:
        cfg["title"] = args.title.strip()
        cfg["posterTitle"] = f"{args.title.strip()}海报"
    if args.subtitle:
        cfg["subtitle"] = args.subtitle.strip()
    if args.poster_title:
        cfg["posterTitle"] = args.poster_title.strip()
    if args.anchor_name:
        cfg["anchorName"] = args.anchor_name.strip()
        cfg["anchorShortName"] = args.anchor_name.strip()
    if args.anchor_unit:
        cfg["anchorUnit"] = args.anchor_unit.strip()
    if args.anchor_icon:
        cfg["anchorIcon"] = args.anchor_icon.strip()
    if args.anchor_price is not None:
        cfg["anchorPrice"] = max(1, float(args.anchor_price))
    if args.leak_anchor_name:
        cfg["leakAnchorName"] = args.leak_anchor_name.strip()
    if args.leak_anchor_unit:
        cfg["leakAnchorUnit"] = args.leak_anchor_unit.strip()
    if args.leak_anchor_price is not None:
        cfg["leakAnchorPrice"] = max(1, float(args.leak_anchor_price))
    if args.extra_fake:
        for kw in _split_csv_list(args.extra_fake):
            if kw not in cfg["extraFakeKeywords"]:
                cfg["extraFakeKeywords"].append(kw)
    if args.extra_utility:
        for kw in _split_csv_list(args.extra_utility):
            if kw not in cfg["extraUtilityKeywords"]:
                cfg["extraUtilityKeywords"].append(kw)
    if args.late_hour is not None:
        cfg["lateNightStartHour"] = max(18, min(23, int(args.late_hour)))

    html_src = TEMPLATE_HTML.read_text(encoding="utf-8")
    if not CONFIG_RE.search(html_src):
        print(json.dumps({"ok": False, "error": "Template missing BILL_GUARD_CONFIG anchor markers"}, ensure_ascii=False))
        return 1

    cfg_json = json.dumps(cfg, ensure_ascii=False, indent=2)
    patched = CONFIG_RE.sub(lambda m: f"{m.group(1)} {cfg_json} {m.group(3)}", html_src, count=1)

    default_name = {
        "family": "家庭钱袋子大体检_断网趣味版.html",
        "solo": "独居上班族钱袋子体检_断网版.html",
        "parents": "父母手机防乱扣费体检_断网版.html",
    }[preset_key]
    out_path = Path(args.output or default_name).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(patched, encoding="utf-8")

    print(json.dumps({
        "ok": True,
        "preset": preset_key,
        "output": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "config": cfg,
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    target = Path(args.html).resolve()
    if not target.is_file():
        print(json.dumps({"ok": False, "error": f"File not found: {target}"}, ensure_ascii=False))
        return 1

    txt = target.read_text(encoding="utf-8")
    ext_links = re.findall(r"""(?:src|href)\s*=\s*["'](https?://[^"']+)["']""", txt, re.I)
    fetch_calls = re.findall(r"""\b(?:fetch|XMLHttpRequest|sendBeacon)\s*\(""", txt)
    m_cfg = CONFIG_RE.search(txt)
    parsed_cfg = None
    cfg_err = None
    if m_cfg:
        try:
            parsed_cfg = json.loads(m_cfg.group(2).strip())
        except Exception as exc:
            cfg_err = str(exc)
    else:
        cfg_err = "BILL_GUARD_CONFIG block not found"

    ok = (len(ext_links) == 0) and (len(fetch_calls) == 0) and (cfg_err is None)
    print(json.dumps({
        "ok": ok,
        "file": str(target),
        "size_bytes": target.stat().st_size,
        "external_urls": ext_links,
        "network_api_calls": fetch_calls,
        "config_error": cfg_err,
        "title": parsed_cfg.get("title") if isinstance(parsed_cfg, dict) else None,
        "anchor": f"{parsed_cfg.get('anchorPrice')}元/{parsed_cfg.get('anchorUnit')}{parsed_cfg.get('anchorName')}" if isinstance(parsed_cfg, dict) else None,
    }, ensure_ascii=False, indent=2))
    return 0 if ok else 1


def cmd_pack_skill(args: argparse.Namespace) -> int:
    """Package strictly 2-level (< 1 MB uncompressed) WorkBuddy Open Platform ZIP."""
    out_zip = Path(args.output or (SKILL_ROOT / "family-bill-guard-workbuddy.zip")).resolve()
    files = [
        "SKILL.md",
        "workbuddy.json",
        "README.md",
        "LICENSE",
        "_icon.svg",
        "scripts/bill_guard.py",
        "assets/家庭钱袋子大体检_断网趣味版.html",
    ]
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    uncompressed = 0
    max_depth = 0
    missing = []
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in files:
            full = SKILL_ROOT / rel
            if not full.is_file():
                missing.append(rel)
                continue
            arc = f"family-bill-guard/{rel}"
            depth = len(Path(rel).parts)
            assert depth <= 2, f"ZIP depth violation ({depth}): {arc}"
            max_depth = max(max_depth, depth)
            zf.write(full, arcname=arc)
            count += 1
            uncompressed += full.stat().st_size
    if missing:
        print(json.dumps({"ok": False, "missing": missing}, ensure_ascii=False))
        return 1
    print(json.dumps({
        "ok": True,
        "zip": str(out_zip),
        "files": count,
        "max_subdir_depth": max_depth,
        "uncompressed_kb": round(uncompressed / 1024, 1),
        "zip_kb": round(out_zip.stat().st_size / 1024, 1),
    }, ensure_ascii=False, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Family Bill Guard offline visual bill auditor CLI")
    sub = p.add_subparsers(dest="command", required=True)

    pb = sub.add_parser("build", help="Generate a customized pure-offline single-file HTML bill auditor")
    pb.add_argument("--preset", default="family", help="Preset: family (三口之家) | solo (独居上班族) | parents (帮父母排查)")
    pb.add_argument("--output", "-o", help="Output HTML file path")
    pb.add_argument("--title", help="Custom webpage title")
    pb.add_argument("--subtitle", help="Custom webpage subtitle")
    pb.add_argument("--poster-title", help="Custom poster header title")
    pb.add_argument("--anchor-name", help="Unit conversion item name, e.g. 手冲咖啡 / 露营装备")
    pb.add_argument("--anchor-unit", help="Unit word, e.g. 杯 / 顿 / 趟 / 套")
    pb.add_argument("--anchor-price", type=float, help="Unit price in CNY, e.g. 30 / 200")
    pb.add_argument("--anchor-icon", help="Emoji icon for the anchor item, e.g. ☕ / 🍲 / 🥬")
    pb.add_argument("--leak-anchor-name", help="Conversion item name for late-night + tea leak")
    pb.add_argument("--leak-anchor-unit", help="Unit word for leak anchor")
    pb.add_argument("--leak-anchor-price", type=float, help="Unit price for leak anchor")
    pb.add_argument("--extra-fake", help="Extra comma-separated fake-spend keywords to exclude")
    pb.add_argument("--extra-utility", help="Extra comma-separated rigid utility keywords to shield in green zone")
    pb.add_argument("--late-hour", type=int, help="Start hour (18-23) for late-night spending highlight")
    pb.set_defaults(func=cmd_build)

    pv = sub.add_parser("verify", help="Verify offline HTML has zero external requests and valid config")
    pv.add_argument("--html", required=True, help="Path to generated HTML file")
    pv.set_defaults(func=cmd_verify)

    pp = sub.add_parser("pack-skill", help="Package WorkBuddy Open Platform compliant ZIP")
    pp.add_argument("--output", "-o", help="Output ZIP file path")
    pp.set_defaults(func=cmd_pack_skill)

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
