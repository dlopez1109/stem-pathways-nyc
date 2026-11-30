"""Offline checks for hand-written translations."""

import re

import i18n


def test_every_string_has_all_languages():
    assert i18n.missing_translations() == []


def test_placeholders_match_english():
    for key, entries in i18n.STRINGS.items():
        wanted = set(re.findall(r"{(\w+)}", key))
        for lang, text in entries.items():
            assert set(re.findall(r"{(\w+)}", text)) == wanted, (key, lang)


def test_fallback_and_formatting():
    assert i18n.translate("Dashboard", "en") == "Dashboard"
    assert i18n.translate("Dashboard", "es") == "Panel principal"
    assert i18n.translate("Not in the dictionary", "ht") == "Not in the dictionary"
    assert i18n.translate("Welcome back, {name}", "zh-CN", name="Ana") == "欢迎回来，Ana"
    assert i18n.normalize_language("ZH-cn") == "zh-CN"
    assert i18n.normalize_language("xx") == "en"


def test_app_text_used_with_T_has_translations():
    source = open("app.py", encoding="utf-8").read()
    used = set(re.findall(r'\bTH?\("((?:[^"\\]|\\.)+)"', source))
    used |= set(re.findall(r"\bTH?\('((?:[^'\\]|\\.)+)'", source))
    missing = sorted(text for text in used if text not in i18n.STRINGS)
    assert missing == [], missing
