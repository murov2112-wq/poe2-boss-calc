from __future__ import annotations

import argparse
import base64
import gzip
import html as html_lib
import itertools
import json
import os
import re
import statistics
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

OUT_PATH = Path("data/prices.json")
SCHEMA_VERSION = 6

LEAGUE_CANDIDATES = [
    x.strip()
    for x in os.environ.get(
        "POE2_LEAGUES",
        "Conquerors of Wraeclast,Standard",
    ).split(",")
    if x.strip()
]

USER_AGENT = os.environ.get(
    "POE2_USER_AGENT",
    "OAuth poe2-boss-calc/4.0 (contact: murov2112-wq@github)",
)
WIKI_USER_AGENT = "poe2-boss-calc/4.0 (https://github.com/murov2112-wq/poe2-boss-calc)"
ENABLE_WIKI_TOOLTIPS = os.environ.get("POE2_DISABLE_WIKI", "").strip() not in ("1", "true", "yes")
REFRESH_TOOLTIPS = os.environ.get("POE2_REFRESH_TOOLTIPS", "").strip() in ("1", "true", "yes")
WIKI_API_URLS = [
    "https://www.poe2wiki.net/w/api.php",
    "https://www.poe2wiki.net/api.php",
]
POESESSID = os.environ.get("POESESSID", "").strip()
ENABLE_TRADE2 = os.environ.get("POE2_DISABLE_TRADE", "").strip() not in ("1", "true", "yes")
TRADE2_DELAY_SEC = float(os.environ.get("POE2_TRADE_DELAY", "2.2"))
TRADE2_BASE_URL = os.environ.get("POE2_TRADE_BASE", "https://www.pathofexile.com").rstrip("/")

# Expanded PoE 2 poe.ninja exchange overview types (covers singular/plural & league-specific tabs)
EXCHANGE_TYPES = [
    "Currency",
    "Fragments",
    "ForgemarksAndBloodmarks",
    "Forgemarks",
    "Bloodmarks",
    "Verisium",
    "VerisiumOres",
    "AbyssalBones",
    "Abyss",
    "AbyssBones",
    "AbyssCurrency",
    "Bones",
    "Expedition",
    "ExpeditionCurrency",
    "Ores",
    "StarlitOres",
    "ExpeditionOres",
    "LineageSupportGems",
    "SoulCores",
    "Runes",
    "Augments",
    "Socketables",
    "Idols",
    "Breach",
    "Ritual",
    "Delirium",
    "Omens",
    "Omen",
    "Talismans",
    "Essences",
    "Essence",
    "Ultimatum",
    "InscribedUltimatum",
    "UncutGems",
    "Catalysts",
    "DistilledEmotions",
    "LiquidEmotions",
    "ReliquaryKeys",
    "VaultKeys",
    "Conquerors",
    "Sanguar",
    "Bloodline",
    "Misc",
    "Miscellaneous",
    "Consumables",
    "Tablets",
    "PrecursorTablets",
]

# Expanded PoE 2 poe.ninja stash overview types (checked for Uniques + non-unique fallbacks)
STASH_ITEM_TYPES = [
    "UniqueAccessories",
    "Verisium",
    "ForgemarksAndBloodmarks",
    "UniqueWeapons",
    "UniqueArmours",
    "UniqueJewels",
    "UniqueFlasks",
    "UniqueRelics",
    "UniqueCharms",
    "UniqueMaps",
    "Currency",
    "AbyssalBones",
    "Abyss",
    "Expedition",
    "Ores",
    "StarlitOres",
    "Augments",
    "Socketables",
    "Runes",
    "SoulCores",
    "Idols",
    "Omens",
    "Essences",
    "LineageSupportGems",
    "ReliquaryKeys",
    "SkillGems",
    "Fragments",
    "BaseTypes",
    "Misc",
]

# Optional legacy-style stash/current/currency/overview types
STASH_CURRENCY_TYPES = [
    "Currency",
    "Fragments",
    "ForgemarksAndBloodmarks",
    "Verisium",
    "Idols",
    "Abyss",
    "AbyssalBones",
    "Expedition",
    "Sanguar",
    "Conquerors",
]

# Explicit poe.ninja URL category slug hints (HTTP-verified before writing to prices.json)
CAT_SLUG_HINTS: dict[str, list[str]] = {
    "Currency": ["currency"],
    "ForgemarksAndBloodmarks": ["forgemarks-and-bloodmarks"],
    "Forgemarks": ["forgemarks-and-bloodmarks"],
    "Bloodmarks": ["forgemarks-and-bloodmarks"],
    "Verisium": ["verisium"],
    "VerisiumOres": ["verisium"],
    "Fragments": ["fragments", "currency"],
    "Abyss": ["abyssal-bones", "abyss-bones", "abyss-currency", "abyss", "bones", "currency"],
    "AbyssalBones": ["abyssal-bones", "abyss-bones", "abyss-currency", "abyss", "bones", "currency"],
    "AbyssBones": ["abyss-bones", "abyssal-bones", "abyss", "bones", "currency"],
    "AbyssCurrency": ["abyssal-bones", "abyss-currency", "abyss", "currency"],
    "Bones": ["abyssal-bones", "bones", "abyss-bones", "currency"],
    "Expedition": ["expedition", "starlit-ores", "ores", "currency"],
    "ExpeditionCurrency": ["expedition", "currency"],
    "Ores": ["ores", "starlit-ores", "expedition", "currency"],
    "StarlitOres": ["starlit-ores", "ores", "expedition", "currency"],
    "ExpeditionOres": ["ores", "expedition", "currency"],
    "LineageSupportGems": ["lineage-support-gems"],
    "SoulCores": ["soul-cores", "runes", "augments", "socketables"],
    "Runes": ["runes", "soul-cores", "augments", "socketables"],
    "Augments": ["augments", "socketables", "runes", "soul-cores"],
    "Socketables": ["socketables", "augments", "runes", "soul-cores"],
    "Idols": ["idols"],
    "Breach": ["breach", "fragments", "currency"],
    "Ritual": ["ritual", "omens", "currency"],
    "Delirium": ["delirium", "distilled-emotions", "liquid-emotions", "currency"],
    "Omens": ["omens", "ritual"],
    "Omen": ["omens", "ritual"],
    "Talismans": ["talismans", "currency"],
    "Essences": ["essences"],
    "Essence": ["essences"],
    "ReliquaryKeys": ["reliquary-keys", "fragments", "currency"],
    "VaultKeys": ["reliquary-keys", "fragments", "currency"],
    "DistilledEmotions": ["distilled-emotions", "liquid-emotions", "delirium"],
    "LiquidEmotions": ["liquid-emotions", "distilled-emotions", "delirium"],
    "Conquerors": ["conquerors", "currency", "fragments"],
    "Sanguar": ["sanguar", "currency", "fragments"],
    "Bloodline": ["bloodline", "sanguar", "currency", "fragments"],
}

ENTRY_TARGETS: dict[str, dict[str, list[str]]] = {
    "tangmazu": {
        "ef_tang_1": ["raven's reflection", "ravens-reflection"],
    },
    "arbiter": {
        "ef_arb_1": ["ancient crisis fragment", "ancient-crisis-fragment"],
        "ef_arb_2": ["faded crisis fragment", "faded-crisis-fragment"],
        "ef_arb_3": ["weathered crisis fragment", "weathered-crisis-fragment"],
    },
    "divinity": {
        "ef_div_1": ["origin core", "origin-core"],
    },
    "xesht": {
        "ef_xes_1": ["breachlord sac", "breachlord-sac"],
    },
    "bodach": {
        "ef_bod_1": ["call of the shadows", "call-of-the-shadows"],
    },
    "aberration": {
        "ef_abe_1": ["the triskelion reforged", "the-triskelion-reforged", "triskelion reforged"],
    },
    "kulemak": {
        "ef_kul_1": ["kulemak's invitation", "kulemaks-invitation"],
    },
    "sevira": {
        "ef_sev_1": ["sevira's first signet", "seviras-first-signet"],
        "ef_sev_2": ["sevira's second signet", "seviras-second-signet"],
        "ef_sev_3": ["sevira's third signet", "seviras-third-signet"],
    },
}

ENTRY_DISPLAY_NAMES: dict[str, str] = {
    "ef_tang_1": "Raven's Reflection",
    "ef_arb_1": "Ancient Crisis Fragment",
    "ef_arb_2": "Faded Crisis Fragment",
    "ef_arb_3": "Weathered Crisis Fragment",
    "ef_div_1": "Origin Core",
    "ef_xes_1": "Breachlord Sac",
    "ef_bod_1": "Call of the Shadows",
    "ef_abe_1": "The Triskelion Reforged",
    "ef_kul_1": "Kulemak's Invitation",
    "ef_sev_1": "Sevira's First Signet",
    "ef_sev_2": "Sevira's Second Signet",
    "ef_sev_3": "Sevira's Third Signet",
}

ITEM_TARGETS: dict[str, list[str]] = {
    # 1. Tangmazu, The Raven Trickster
    "r1": ["veilpiercer"],
    "r2": ["sadist's mercy", "sadists-mercy"],
    "r3": ["the auspex", "the-auspex"],
    "r4": ["horror's flight", "horrors-flight"],
    "r5": ["the raven's flock", "the-ravens-flock"],
    "r6": ["split personality", "split-personality"],
    "r7": ["tangmazu's thurible", "tangmazus-thurible"],
    "r8": ["trickster's shard", "tricksters-shard"],
    "r9": ["raven-touched shard", "raven-touched-shard"],
    # 2. The Arbiter of Ash (Uber Lv 84)
    "a1": ["prism of belief", "prism-of-belief"],
    "a2": ["morior invictus", "morior-invictus"],
    "a3": ["sacred flame", "sacred-flame"],
    "a4": ["solus ipse", "solus-ipse"],
    "a5": ["ab aeterno", "ab-aeterno"],
    "a6": ["sine aequo", "sine-aequo"],
    "a7": ["arbiter's ignition", "arbiters-ignition"],
    "a8": ["the arbiter's reliquary key", "the-arbiters-reliquary-key", "arbiter's reliquary key"],
    # 3. The Arbiter of Divinity (Uber)
    "d1": ["decree of loyalty", "decree-of-loyalty"],
    "d2": ["decree of acuity", "decree-of-acuity"],
    "d3": ["decree of flight", "decree-of-flight"],
    "d4": ["opportunity"],
    "d5": ["the ordained", "the-ordained"],
    "d6": ["immaculate adherence", "immaculate-adherence"],
    "d7": ["arbiter's reach", "arbiters-reach"],
    "d8": ["prototype seventeen", "prototype-seventeen"],
    "d9": ["her declaration", "her-declaration"],
    "d10": ["seraph's heart", "seraphs-heart"],
    # 4. Xesht, We That Are One (Uber)
    "x1": ["controlled metamorphosis", "controlled-metamorphosis"],
    "x2": ["hand of wisdom and action", "hand-of-wisdom-and-action"],
    "x3": ["the pandemonius", "the-pandemonius"],
    "x4": ["xoph's blood", "xophs-blood"],
    "x5": ["choir of the storm", "choir-of-the-storm"],
    "x6": ["skin of the loyal", "skin-of-the-loyal"],
    "x7": ["beyond reach", "beyond-reach"],
    "x8": ["uul-netol's embrace", "uul-netols-embrace"],
    "x9": ["xesht's reliquary key", "xeshts-reliquary-key"],
    "x10": ["xoph's pyre", "xophs-pyre"],
    "x11": ["tul's stillness", "tuls-stillness"],
    "x12": ["esh's radiance", "eshs-radiance"],
    # 5. The Bodach (Uber)
    "b1": ["sylvan's effigy", "sylvans-effigy"],
    "b2": ["periphery"],
    "b3": ["forgotten warden", "forgotten-warden"],
    "b4": ["liminal coil", "liminal-coil"],
    "b5": ["vestige of darkness", "vestige-of-darkness"],
    "b6": ["carved majesty", "carved-majesty"],
    "b7": ["carved mischief", "carved-mischief"],
    "b8": ["carved cunning", "carved-cunning"],
    "b9": ["carved tenacity", "carved-tenacity"],
    "b10": ["mórrigan's insight", "morrigan's insight", "morrigans-insight"],
    "b11": ["catha's brilliance", "cathas-brilliance", "cátha's brilliance", "catha brilliance"],
    # 6. The Aberration (Uber)
    "ab1": ["twisted empyrean", "twisted-empyrean"],
    "ab4": ["warding starlit ore", "warding-starlit-ore", "starlit ore warding", "starlit-ore-warding"],
    "ab5": ["venerable starlit ore", "venerable-starlit-ore", "starlit ore venerable", "starlit-ore-venerable"],
    "ab6": ["revered starlit ore", "revered-starlit-ore", "starlit ore revered", "starlit-ore-revered"],
    "ab13": ["veridical starlit ore", "veridical-starlit-ore", "starlit ore veridical", "starlit-ore-veridical"],
    "ab7": ["olroth's conviction", "olroths-conviction"],
    "ab8": ["olroth's hubris", "olroths-hubris"],
    "ab9": ["emergent protection", "emergent-protection"],
    "ab10": ["emergent possibility", "emergent-possibility"],
    "ab11": ["emergent vigour", "emergent-vigour", "emergent vigor", "emergent-vigor"],
    "ab12": ["emergent instinct", "emergent-instinct"],
    # 7. Vessel of Kulemak (Fully Empowered / Uber)
    "k1": ["undying hate", "undying-hate"],
    "k2": ["the master's reach", "the-masters-reach"],
    "k3": ["the unborn lich", "the-unborn-lich"],
    "k4": ["darkness enthroned", "darkness-enthroned"],
    "k10": ["the watcher in the dark", "the-watcher-in-the-dark", "watcher in the dark"],
    "k5": ["ancient jawbone", "ancient-jawbone", "ancient jaw bone", "ancient-jaw-bone"],
    "k6": ["ancient rib", "ancient-rib"],
    "k7": ["ancient collarbone", "ancient-collarbone", "ancient collar bone", "ancient-collar-bone"],
    "k8": ["grip of kulemak", "grip-of-kulemak"],
    "k9": ["tecrod's revenge", "tecrods-revenge"],
    # 8. Sevira, Sovereign of Silas (Uber)
    "s1": ["pale sovereign's demand", "pale-sovereigns-demand"],
    "s2": ["reins of the lord", "reins-of-the-lord"],
    "s3": ["belmund's bane", "belmunds-bane"],
    "s4": ["belmund's bandolier", "belmunds-bandolier"],
    "s5": ["cradle of blood", "cradle-of-blood"],
    "s6": ["penance"],
    "s7": ["sable edge", "sable-edge"],
    "s8": [
        "bloodvial of sevira",
        "bloodvial-of-sevira",
        "blood vial of sevira",
        "blood-vial-of-sevira",
        "sevira's bloodvial",
        "seviras-bloodvial",
        "sevira's blood vial",
        "seviras-blood-vial",
    ],
    "s9": ["greatwolf's bane", "greatwolfs-bane"],
    "s10": ["sevira's devotion", "seviras-devotion"],
    "s11": ["sevira's malice", "seviras-malice"],
    "s12": ["silas' hunger", "silas's hunger", "silas-hunger"],
}

# Items that MUST pull strictly from poe.ninja and keep label "Ninja" (NEVER swap to Trade2!).
NINJA_STRICT_IDS: set[str] = {
    "s8",
    "ab4", "ab5", "ab6", "ab13",
    "k5", "k6", "k7",
    "b6", "b7", "b8", "b9",
}

# Verified canonical poe.ninja URL paths (NEVER overwritten with Trade links, prevents 404s)
NINJA_URL_OVERRIDES: dict[str, str] = {
    "s8": "forgemarks-and-bloodmarks/bloodvial-of-sevira",
    "ab4": "verisium?name=Warding+Starlit+Ore",
    "ab5": "verisium?name=Venerable+Starlit+Ore",
    "ab6": "verisium?name=Revered+Starlit+Ore",
    "ab13": "verisium?name=Veridical+Starlit+Ore",
    "k5": "abyssal-bones/ancient-jawbone",
    "k6": "abyssal-bones/ancient-rib",
    "k7": "abyssal-bones/ancient-collarbone",
    "b6": "idols/carved-majesty",
    "b7": "idols/carved-mischief",
    "b8": "idols/carved-cunning",
    "b9": "idols/carved-tenacity",
    # All Lineage Support Gems always keep canonical poe.ninja links
    "r7": "lineage-support-gems/tangmazus-thurible",
    "r8": "lineage-support-gems/tricksters-shard",
    "a7": "lineage-support-gems/arbiters-ignition",
    "d7": "lineage-support-gems/arbiters-reach",
    "d8": "lineage-support-gems/prototype-seventeen",
    "d9": "lineage-support-gems/her-declaration",
    "d10": "lineage-support-gems/seraphs-heart",
    "x8": "lineage-support-gems/uul-netols-embrace",
    "x10": "lineage-support-gems/xophs-pyre",
    "x11": "lineage-support-gems/tuls-stillness",
    "x12": "lineage-support-gems/eshs-radiance",
    "b10": "lineage-support-gems/morrigans-insight",
    "b11": "lineage-support-gems/cathas-brilliance",
    "ab7": "lineage-support-gems/olroths-conviction",
    "ab8": "lineage-support-gems/olroths-hubris",
    "k9": "lineage-support-gems/tecrods-revenge",
    "s9": "lineage-support-gems/greatwolfs-bane",
    "s10": "lineage-support-gems/seviras-devotion",
    "s11": "lineage-support-gems/seviras-malice",
    "s12": "lineage-support-gems/silas-hunger",
}

UNIQUE_ITEMS: dict[str, dict] = {
    # Raven
    "r1": {"name": "Veilpiercer"},
    "r2": {"name": "Sadist's Mercy"},
    "r3": {"name": "The Auspex"},
    "r4": {"name": "Horror's Flight"},
    "r5": {"name": "The Raven's Flock"},
    "r6": {"name": "Split Personality"},
    # Arbiter of Ash
    "a1": {"name": "Prism of Belief", "ilvl_min": 84},
    "a2": {"name": "Morior Invictus", "ilvl_min": 84},
    "a3": {"name": "Sacred Flame"},
    "a4": {"name": "Solus Ipse"},
    "a5": {"name": "Ab Aeterno"},
    "a6": {"name": "Sine Aequo"},
    # Arbiter of Divinity
    "d1": {"name": "Decree of Loyalty"},
    "d2": {"name": "Decree of Acuity"},
    "d3": {"name": "Decree of Flight"},
    "d4": {"name": "Opportunity"},
    "d5": {"name": "The Ordained"},
    "d6": {"name": "Immaculate Adherence"},
    # Xesht
    "x1": {"name": "Controlled Metamorphosis"},
    "x2": {"name": "Hand of Wisdom and Action"},
    "x3": {"name": "The Pandemonius"},
    "x4": {"name": "Xoph's Blood"},
    "x5": {"name": "Choir of the Storm"},
    "x6": {"name": "Skin of the Loyal"},
    "x7": {"name": "Beyond Reach"},
    # The Bodach
    "b1": {"name": "Sylvan's Effigy"},
    "b2": {"name": "Periphery"},
    "b3": {"name": "Forgotten Warden"},
    "b4": {"name": "Liminal Coil"},
    "b5": {"name": "Vestige of Darkness"},
    # The Aberration
    "ab1": {"name": "Twisted Empyrean"},
    # Vessel of Kulemak
    "k1": {"name": "Undying Hate"},
    "k2": {"name": "The Master's Reach"},
    "k3": {"name": "The Unborn Lich"},
    "k4": {"name": "Darkness Enthroned"},
    "k10": {"name": "The Watcher in the Dark"},
    "k8": {"name": "Grip of Kulemak"},
    # Sevira
    "s1": {"name": "Pale Sovereign's Demand"},
    "s2": {"name": "Reins of the Lord"},
    "s3": {"name": "Belmund's Bane"},
    "s4": {"name": "Belmund's Bandolier"},
    "s5": {"name": "Cradle of Blood"},
    "s6": {"name": "Penance"},
    "s7": {"name": "Sable Edge"},
}

WIKI_TOOLTIP_TITLES: dict[str, str] = {
    "ef_div_1": "Origin Core",
    "ef_xes_1": "Breachlord Sac",
    "ef_bod_1": "Call of the Shadows",
    "ef_abe_1": "The Triskelion Reforged",
    "ef_kul_1": "Kulemak's Invitation",
    "ef_sev_1": "Sevira's First Signet",
    "ef_sev_2": "Sevira's Second Signet",
    "ef_sev_3": "Sevira's Third Signet",
    "d1": "Decree of Loyalty",
    "d2": "Decree of Acuity",
    "d3": "Decree of Flight",
    "d4": "Opportunity",
    "d5": "The Ordained",
    "d6": "Immaculate Adherence",
    "d7": "Arbiter's Reach",
    "d8": "Prototype Seventeen",
    "d9": "Her Declaration",
    "d10": "Seraph's Heart",
    "x1": "Controlled Metamorphosis",
    "x2": "Hand of Wisdom and Action",
    "x3": "The Pandemonius",
    "x4": "Xoph's Blood",
    "x5": "Choir of the Storm",
    "x6": "Skin of the Loyal",
    "x7": "Beyond Reach",
    "x8": "Uul-Netol's Embrace",
    "x9": "Xesht's Reliquary Key",
    "x10": "Xoph's Pyre",
    "x11": "Tul's Stillness",
    "x12": "Esh's Radiance",
    "b1": "Sylvan's Effigy",
    "b2": "Periphery",
    "b3": "Forgotten Warden",
    "b4": "Liminal Coil",
    "b5": "Vestige of Darkness",
    "b6": "Carved Majesty",
    "b7": "Carved Mischief",
    "b8": "Carved Cunning",
    "b9": "Carved Tenacity",
    "b10": "Mórrigan's Insight",
    "b11": "Catha's Brilliance",
    "ab1": "Twisted Empyrean",
    "ab4": "Warding Starlit Ore",
    "ab5": "Venerable Starlit Ore",
    "ab6": "Revered Starlit Ore",
    "ab13": "Veridical Starlit Ore",
    "ab7": "Olroth's Conviction",
    "ab8": "Olroth's Hubris",
    "ab9": "Emergent Protection",
    "ab10": "Emergent Possibility",
    "ab11": "Emergent Vigour",
    "ab12": "Emergent Instinct",
    "k1": "Undying Hate",
    "k2": "The Master's Reach",
    "k3": "The Unborn Lich",
    "k4": "Darkness Enthroned",
    "k10": "The Watcher in the Dark",
    "k5": "Ancient Jawbone",
    "k6": "Ancient Rib",
    "k7": "Ancient Collarbone",
    "k8": "Grip of Kulemak",
    "k9": "Tecrod's Revenge",
    "s1": "Pale Sovereign's Demand",
    "s2": "Reins of the Lord",
    "s3": "Belmund's Bane",
    "s4": "Belmund's Bandolier",
    "s5": "Cradle of Blood",
    "s6": "Penance",
    "s7": "Sable Edge",
    "s8": "Bloodvial of Sevira",
    "s9": "Greatwolf's Bane",
    "s10": "Sevira's Devotion",
    "s11": "Sevira's Malice",
    "s12": "Silas' Hunger",
}

TRADE2_ITEM_TARGETS: dict[str, dict] = {
    # Shard: tangmazu (2 uniques + 8 variants = 10 queries)
    "r6": {
        "shard": "tangmazu",
        "name": "Split Personality",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "r4": {
        "shard": "tangmazu",
        "name": "Horror's Flight",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    # Shard: arbiters (7 queries)
    "a1": {
        "shard": "arbiters",
        "name": "Prism of Belief",
        "identified": False,
        "corrupted": None,
        "ilvl_min": 84,
        "fallback_clean": False,
    },
    "a2": {
        "shard": "arbiters",
        "name": "Morior Invictus",
        "identified": False,
        "corrupted": None,
        "ilvl_min": 84,
        "fallback_clean": False,
    },
    "a3": {
        "shard": "arbiters",
        "name": "Sacred Flame",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "a6": {
        "shard": "arbiters",
        "name": "Sine Aequo",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "d1": {
        "shard": "arbiters",
        "name": "Decree of Loyalty",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "d5": {
        "shard": "arbiters",
        "name": "The Ordained",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "d6": {
        "shard": "arbiters",
        "name": "Immaculate Adherence",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    # Shard: xesht (2 uniques + 6 CM rings = 8 queries)
    "x1": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "x2": {
        "shard": "xesht",
        "name": "Hand of Wisdom and Action",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    # Shard: pinnacles (8 queries)
    "b1": {
        "shard": "pinnacles",
        "name": "Sylvan's Effigy",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "b2": {
        "shard": "pinnacles",
        "name": "Periphery",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "ab1": {
        "shard": "pinnacles",
        "name": "Twisted Empyrean",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "k1": {
        "shard": "pinnacles",
        "name": "Undying Hate",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "k2": {
        "shard": "pinnacles",
        "name": "The Master's Reach",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "k10": {
        "shard": "pinnacles",
        "name": "The Watcher in the Dark",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "s1": {
        "shard": "pinnacles",
        "name": "Pale Sovereign's Demand",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "s2": {
        "shard": "pinnacles",
        "name": "Reins of the Lord",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
}

TRADE2_VARIANT_TARGETS: dict[str, dict] = {
    "sp_shadow": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_2218479786"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_ranger": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_3116298775"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_warrior": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_1359862146"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_sorceress": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_3359496001"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_mercenary": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_738592688"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_templar": {
        "shard": "tangmazu",
        "stats_filters": [{"id": "explicit.stat_1688294122"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "hf_raven": {
        "shard": "tangmazu",
        "name": "Horror's Flight",
        "stats_filters": [{"id": "explicit.stat_3198163869"}],
        "identified": None,
        "corrupted": False,
        "ilvl_min": None,
        "fallback_any_corrupt": True,
    },
    "au_raven": {
        "shard": "tangmazu",
        "name": "The Auspex",
        "stats_filters": [{"id": "explicit.stat_3198163869"}],
        "identified": None,
        "corrupted": False,
        "ilvl_min": None,
        "fallback_any_corrupt": True,
    },
    "cm_massive": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "massive",
        "stats_filters": [{"id": "explicit.stat_3642528642|8"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "cm_verylarge": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "very large",
        "stats_filters": [{"id": "explicit.stat_3642528642|7"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "cm_large": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "large",
        "stats_filters": [{"id": "explicit.stat_3642528642|6"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "cm_medlarge": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "medium-large",
        "stats_filters": [{"id": "explicit.stat_3642528642|5"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "cm_medium": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "medium",
        "stats_filters": [{"id": "explicit.stat_3642528642|4"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "cm_small": {
        "shard": "xesht",
        "name": "Controlled Metamorphosis",
        "type": "Diamond",
        "cm_ring": "small",
        "stats_filters": [{"id": "explicit.stat_3642528642|2"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
}

SHARD_NAMES = (
    "tangmazu", "arbiters", "xesht", "pinnacles",
    "darkness_1", "darkness_2", "darkness_3",
    "morior_1", "morior_2", "morior_3",
)
DARKNESS_MIN_EFFECT_ROLL = 80
DARKNESS_EFFECT_STAT_ID = "explicit.stat_2081918629"  # #% increased effect of Socketed Augment Items
DARKNESS_ANCHOR_SLOT_STAT_ID = "explicit.stat_1087787187"  # Verified Body Armours slot stat on Darkness Enthroned

# ==============================================================================
# Morior Invictus — Option B (Optimal 25 combos across morior_1..3 + floor + all 10 mods)
# ==============================================================================
MORIOR_DEFAULT_SOCKET_FILTER = {"group": "equipment_filters", "id": "rune_sockets"}
MORIOR_ALL_MODS: tuple[dict, ...] = (
    {"key": "spirit",     "label": "Spirit",      "tier": "S"},
    {"key": "global_def", "label": "Global Def",  "tier": "S"},
    {"key": "all_res",    "label": "All Res",     "tier": "A"},
    {"key": "all_attr",   "label": "All Attr",    "tier": "A"},
    {"key": "life",       "label": "Life",        "tier": "B"},
    {"key": "mana",       "label": "Mana",        "tier": "B"},
    {"key": "chaos_res",  "label": "Chaos Res",   "tier": "B"},
    {"key": "stun",       "label": "Stun Thresh", "tier": "F"},
    {"key": "life_regen", "label": "Life Regen",  "tier": "F"},
    {"key": "crit_red",   "label": "Crit Red",    "tier": "F"},
)
MORIOR_MOD_META: dict[str, dict] = {m["key"]: m for m in MORIOR_ALL_MODS}
MORIOR_COMBAT_MOD_KEYS: tuple[str, ...] = (
    "spirit", "global_def", "all_res", "all_attr", "life", "mana", "chaos_res"
)
MORIOR_CORE_MOD_KEYS: set[str] = {"spirit", "global_def"}


def build_morior_combos_option_b() -> list[dict]:
    """25 optimal 3-mod combos from top-7 combat mods requiring Spirit or Global Def."""
    combos: list[dict] = []
    for trio in itertools.combinations(MORIOR_COMBAT_MOD_KEYS, 3):
        if not (MORIOR_CORE_MOD_KEYS.intersection(trio)):
            continue
        cid = "mor_" + "_".join(trio)
        lbl = " + ".join(MORIOR_MOD_META[k]["label"] for k in trio)
        combos.append({
            "id": cid,
            "label": lbl,
            "mods": list(trio),
        })
    return combos


MORIOR_OPTIMAL_COMBOS: list[dict] = build_morior_combos_option_b()

TRADE_CURRENCY_ALIASES: dict[str, list[str]] = {
    "divine": ["divine", "divine-orb"],
    "div": ["divine", "divine-orb"],
    "chaos": ["chaos", "chaos-orb"],
    "exalted": ["exalted", "exalted-orb"],
    "exalt": ["exalted", "exalted-orb"],
    "annul": ["annul", "orb-of-annulment"],
    "alch": ["alch", "alchemy", "orb-of-alchemy"],
    "vaal": ["vaal", "vaal-orb"],
    "regal": ["regal", "regal-orb"],
    "chance": ["chance", "orb-of-chance"],
    "mirror": ["mirror", "mirror-of-kalandra"],
    "transmute": ["transmute", "orb-of-transmutation"],
    "aug": ["aug", "orb-of-augmentation"],
    "gcp": ["gcp", "gemcutters-prism"],
    "artificers": ["artificers", "artificers-orb"],
}

SLOT_WORDS_RE = (
    r"(?:body armours?|helmets?|gloves?|boots?|shields?|bucklers?|foci|focus|"
    r"wands?|staves|staff|sceptres?|bows?|crossbows?|quarterstaves|quarterstaff|"
    r"spears?|maces?|axes?|swords?|claws?|daggers?|flails?|talismans?|"
    r"martial weapons?|one[- ]hand(?:ed)? weapons?|two[- ]hand(?:ed)? weapons?|"
    r"weapons?|quivers?|belts?|rings?|amulets?|jewels?|armours?)"
)


def norm(text: str) -> str:
    s = unicodedata.normalize("NFKD", str(text or ""))
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower().strip()
    s = s.replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def camel_to_kebab(name: str) -> str:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name or ""))
    return s.lower()


def league_to_ninja_slug(league: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(league or "").lower())


def is_valid_variant_key(key: str) -> bool:
    return key in TRADE2_VARIANT_TARGETS or str(key).startswith("de_")


def normalize_icon_url(raw: str | None) -> str | None:
    if not raw or not isinstance(raw, str):
        return None
    u = raw.strip()
    if not u:
        return None
    if u.startswith("http://") or u.startswith("https://"):
        return u
    if u.startswith("/"):
        return f"https://web.poecdn.com{u}"
    return None


def darkness_slot_cls(label: str) -> str:
    t = str(label or "").lower()
    if "body" in t:
        return "cls-de-body"
    if "glove" in t:
        return "cls-de-gloves"
    if "boot" in t:
        return "cls-de-boots"
    if "helmet" in t or "helm" in t:
        return "cls-de-helmet"
    if "shield" in t or "buckler" in t:
        return "cls-de-shield"
    if any(w in t for w in ("wand", "staff", "staves", "sceptre", "focus", "foci")):
        return "cls-de-caster"
    if any(w in t for w in ("bow", "crossbow", "quiver")):
        return "cls-de-bow"
    if any(w in t for w in ("martial", "weapon", "mace", "axe", "sword", "spear", "claw", "dagger", "flail", "talisman")):
        return "cls-de-weapon"
    return "cls-de-misc"


def encode_trade2_search_url(league: str, query_body: dict) -> str:
    raw = json.dumps(query_body, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    gz = bytearray(gzip.compress(raw, compresslevel=6, mtime=0))
    gz[8] = 0x00
    gz[9] = 0x0a
    token = base64.urlsafe_b64encode(bytes(gz)).decode("ascii").rstrip("=")
    q_league = urllib.parse.quote(league, safe="")
    return f"{TRADE2_BASE_URL}/trade2/search/poe2/{q_league}/{token}"


def build_trade2_web_url(
    league: str,
    name: str | None = None,
    item_type: str | None = None,
    identified: bool | None = None,
    corrupted: bool | None = None,
    ilvl_min: int | None = None,
    stats_filters: list[dict] | None = None,
    sockets_min: int | None = None,
    sockets_max: int | None = None,
    socket_filter: dict | None = None,
) -> str:
    body: dict = {
        "status": {"option": "securable"},
        "stats": [{"type": "and", "filters": list(stats_filters or [])}],
    }
    if name:
        body["name"] = name
    if item_type:
        body["type"] = item_type

    filters: dict = {}
    if ilvl_min:
        filters["type_filters"] = {"filters": {"ilvl": {"min": int(ilvl_min)}}}
    if sockets_min is not None or sockets_max is not None:
        sf = socket_filter if isinstance(socket_filter, dict) else MORIOR_DEFAULT_SOCKET_FILTER
        s_grp = str(sf.get("group") or "equipment_filters")
        s_id = str(sf.get("id") or "rune_sockets")
        s_val: dict = {}
        if sockets_min is not None:
            s_val["min"] = int(sockets_min)
        if sockets_max is not None:
            s_val["max"] = int(sockets_max)
        filters.setdefault(s_grp, {"filters": {}})["filters"][s_id] = s_val
    misc: dict = {}
    if identified is False:
        misc["identified"] = {"option": "false"}
    elif identified is True:
        misc["identified"] = {"option": "true"}
    if corrupted is False:
        misc["corrupted"] = {"option": "false"}
    elif corrupted is True:
        misc["corrupted"] = {"option": "true"}
    if misc:
        filters["misc_filters"] = {"filters": misc}
    if filters:
        body["filters"] = filters
    return encode_trade2_search_url(league, body)


def build_headers(is_trade2: bool = False, is_post: bool = False, is_wiki: bool = False) -> dict[str, str]:
    headers = {
        "User-Agent": WIKI_USER_AGENT if is_wiki else USER_AGENT,
        "Accept": "application/json, text/plain, */*",
    }
    if is_post:
        headers["Content-Type"] = "application/json"
    if is_trade2 and POESESSID:
        headers["Cookie"] = f"POESESSID={POESESSID}"
    return headers


def calc_rate_limit_wait(headers) -> float:
    if not headers:
        return 0.0
    wait = 0.0
    for limit_hdr, state_hdr in (
        ("X-Rate-Limit-Ip", "X-Rate-Limit-Ip-State"),
        ("X-Rate-Limit-Account", "X-Rate-Limit-Account-State"),
    ):
        lim_raw = headers.get(limit_hdr) or ""
        st_raw = headers.get(state_hdr) or ""
        if not lim_raw or not st_raw:
            continue
        lim_parts = [p.strip() for p in lim_raw.split(",") if p.strip()]
        st_parts = [p.strip() for p in st_raw.split(",") if p.strip()]
        for lp, sp in zip(lim_parts, st_parts):
            try:
                max_hits, period, _ = (int(x) for x in lp.split(":")[:3])
                cur_hits, _, active_penalty = (int(x) for x in sp.split(":")[:3])
                if active_penalty > 0:
                    wait = max(wait, min(float(active_penalty) + 1.5, 65.0))
                elif cur_hits >= max_hits:
                    wait = max(wait, min(float(period) + 1.5, 65.0))
                elif cur_hits >= max_hits - 1 and period <= 15:
                    pace = float(period) / max(max_hits, 1)
                    wait = max(wait, min(max(pace + 1.0, 3.0), 12.0))
            except Exception:
                continue
    return wait


def fetch_text(url: str, timeout: int = 15) -> tuple[str | None, int | None]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; poe2-boss-calc/4.0; +https://github.com/murov2112-wq/poe2-boss-calc)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return raw, resp.status
    except urllib.error.HTTPError as e:
        return None, e.code
    except Exception:
        return None, None


def fetch_json(
    url: str,
    data: dict | None = None,
    is_trade2: bool = False,
    is_wiki: bool = False,
) -> tuple[dict | list | None, int | None, float]:
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        headers=build_headers(is_trade2=is_trade2, is_post=(data is not None), is_wiki=is_wiki),
        method="POST" if data is not None else "GET",
    )
    max_attempts = 3 if is_trade2 else 1
    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                rl_wait = calc_rate_limit_wait(resp.headers) if is_trade2 else 0.0
                payload = json.loads(resp.read().decode("utf-8", errors="replace"))
                return payload, resp.status, rl_wait
        except urllib.error.HTTPError as e:
            if e.code == 429 and is_trade2 and attempt < max_attempts:
                retry_after = float(e.headers.get("Retry-After") or 12)
                wait_s = min(max(retry_after + 1.0, 4.0), 65.0)
                print(f"[trade2 429] attempt {attempt}/{max_attempts}, sleeping {wait_s:.1f}s")
                time.sleep(wait_s)
                continue
            if e.code != 404:
                print(f"[http {e.code}] {url}")
            return None, e.code, 0.0
        except Exception as e:
            print(f"[err] {url}: {e}")
            return None, None, 0.0
    return None, 429, 0.0


def parse_trade2_item_catalog(payload: dict | list | None) -> dict[str, dict]:
    uniques: dict[str, dict[str, str]] = {}
    non_uniques: dict[str, dict[str, str]] = {}
    if not isinstance(payload, dict) or not isinstance(payload.get("result"), list):
        return {"uniques": uniques, "non_uniques": non_uniques}

    for group in payload["result"]:
        if not isinstance(group, dict) or not isinstance(group.get("entries"), list):
            continue
        for entry in group["entries"]:
            if not isinstance(entry, dict):
                continue
            name = str(entry.get("name") or "").strip()
            item_type = str(entry.get("type") or "").strip()
            text = str(entry.get("text") or "").strip()
            flags = entry.get("flags") if isinstance(entry.get("flags"), dict) else {}
            is_unique = bool(flags.get("unique")) or bool(name)
            if is_unique and name:
                nk = norm(name)
                if nk and nk not in uniques:
                    uniques[nk] = {"name": name, "type": item_type}
            elif item_type:
                tk = norm(item_type)
                if tk and tk not in non_uniques:
                    non_uniques[tk] = {"type": item_type}
                if text:
                    xk = norm(text)
                    if xk and xk not in non_uniques:
                        non_uniques[xk] = {"type": item_type}

    return {"uniques": uniques, "non_uniques": non_uniques}


def fetch_trade2_item_catalog() -> dict[str, dict]:
    url = f"{TRADE2_BASE_URL}/api/trade2/data/items"
    res, code, _ = fetch_json(url, is_trade2=True)
    if code == 200 and res:
        cat = parse_trade2_item_catalog(res)
        print(
            f"[catalog] loaded GGG Trade2 items: "
            f"{len(cat['uniques'])} uniques, {len(cat['non_uniques'])} non-uniques"
        )
        return cat
    print(f"WARNING: failed to load GGG Trade2 item catalog (code={code})")
    return {"uniques": {}, "non_uniques": {}}


def resolve_spec_with_catalog(spec: dict, catalog: dict[str, dict]) -> dict:
    out = dict(spec)
    uniques = catalog.get("uniques") or {}
    non_uniques = catalog.get("non_uniques") or {}

    if out.get("name"):
        hit = uniques.get(norm(out["name"]))
        if hit:
            out["name"] = hit["name"]
            if hit.get("type"):
                out["type"] = hit["type"]
            else:
                out.pop("type", None)
        else:
            if "type" in out and out["name"] not in ("Controlled Metamorphosis",):
                out.pop("type", None)
    elif out.get("type"):
        hit = non_uniques.get(norm(out["type"]))
        if hit and hit.get("type"):
            out["type"] = hit["type"]

    return out


def load_existing() -> dict:
    if OUT_PATH.exists():
        try:
            data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {
        "schemaVersion": SCHEMA_VERSION,
        "divRate": None,
        "entryCost": 3.3,
        "entryCurr": "div",
        "entries": {},
        "prices": {},
        "variantPrices": {},
        "variantLinks": {},
        "itemVariants": {},
        "itemLinks": {},
        "icons": {},
        "tooltips": {},
        "morior": {},
    }


def pick_number(row: dict, keys: tuple[str, ...]) -> float | None:
    for k in keys:
        v = row.get(k)
        if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
            return float(v)
    return None


def extract_core(payload: dict | list | None) -> tuple[str, dict[str, float]]:
    primary = "divine"
    rates: dict[str, float] = {}
    if isinstance(payload, dict):
        core = payload.get("core")
        if isinstance(core, dict):
            if isinstance(core.get("primary"), str) and core["primary"].strip():
                primary = core["primary"].strip().lower()
            raw_rates = core.get("rates")
            if isinstance(raw_rates, dict):
                for k, v in raw_rates.items():
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
                        rates[str(k).lower()] = float(v)
    return primary, rates


def extract_lines(payload: dict | list | None) -> list[dict]:
    if isinstance(payload, list):
        return [r for r in payload if isinstance(r, dict)]
    if isinstance(payload, dict) and isinstance(payload.get("lines"), list):
        return [r for r in payload["lines"] if isinstance(r, dict)]
    return []


def row_to_div_and_chaos(
    row: dict,
    core_primary: str,
    div_rate: float,
    core_rates: dict[str, float] | None = None,
) -> tuple[float, float] | None:
    pv = pick_number(row, ("primaryValue", "value"))
    if pv is not None:
        if core_primary in ("divine", "divine-orb"):
            return pv, pv * div_rate
        if core_primary in ("chaos", "chaos-orb"):
            return pv / div_rate, pv
        if core_rates:
            if core_rates.get("divine", 0) > 0:
                dv = pv * core_rates["divine"]
                return dv, dv * div_rate
            if core_rates.get("chaos", 0) > 0:
                cv = pv * core_rates["chaos"]
                return cv / div_rate, cv

    dv = pick_number(row, ("divineValue",))
    if dv is not None:
        return dv, dv * div_rate

    cv = pick_number(row, ("chaosValue", "chaosEquivalent"))
    if cv is not None:
        return cv / div_rate, cv

    ev = pick_number(row, ("exaltedValue",))
    if ev is not None and core_rates:
        ex_per_div = core_rates.get("exalted") or core_rates.get("exalted-orb")
        if core_primary in ("divine", "divine-orb") and ex_per_div and ex_per_div > 0:
            dv2 = ev / ex_per_div
            return dv2, dv2 * div_rate

    return None


def format_price(div_val: float, chaos_val: float) -> dict:
    if div_val >= 1.0:
        return {"price": round(div_val, 2), "curr": "div"}
    return {"price": round(chaos_val, 1), "curr": "chaos"}


def build_div_per_currency(
    div_rate: float,
    core_primary: str,
    core_rates: dict[str, float],
    exchange_by_id: dict[str, tuple[dict, str, dict[str, float]]],
) -> dict[str, float]:
    div_per: dict[str, float] = {
        "divine": 1.0,
        "chaos": 1.0 / div_rate,
    }

    for k, units_per_primary in core_rates.items():
        if units_per_primary <= 0:
            continue
        nk = norm(k)
        if core_primary in ("divine", "divine-orb"):
            div_per[nk] = 1.0 / units_per_primary
        elif core_primary in ("chaos", "chaos-orb"):
            div_per[nk] = (1.0 / units_per_primary) / div_rate

    for rid, (row, primary, rates) in exchange_by_id.items():
        pair = row_to_div_and_chaos(row, primary, div_rate, rates)
        if pair and pair[0] > 0:
            div_per.setdefault(rid, pair[0])

    resolved: dict[str, float] = dict(div_per)
    for trade_slug, aliases in TRADE_CURRENCY_ALIASES.items():
        if trade_slug in resolved and resolved[trade_slug] > 0:
            continue
        for alias in aliases:
            na = norm(alias)
            if na in div_per and div_per[na] > 0:
                resolved[trade_slug] = div_per[na]
                break

    return resolved


# ==============================================================================
# poe.ninja PoE 2 live category discovery & HTTP URL verification
# ==============================================================================

def slug_to_pascal(slug: str) -> str:
    return "".join(part.capitalize() for part in str(slug or "").split("-") if part)


def discover_poe_ninja_categories(league_slug: str) -> list[str]:
    if not league_slug:
        return []
    found: list[str] = []
    seen: set[str] = set()

    for page_slug in ("currency", "fragments"):
        url = f"https://poe.ninja/poe2/economy/{league_slug}/{page_slug}"
        html_text, code = fetch_text(url, timeout=15)
        if code != 200 or not html_text:
            print(f"[ninja:cats] failed to fetch {url} (code={code})")
            continue

        pat = re.compile(rf"/poe2/economy/{re.escape(league_slug)}/([a-z0-9-]+)(?:[\"/?#']|$)")
        for m in pat.finditer(html_text):
            cat = m.group(1).strip().lower()
            if cat and cat not in seen and cat not in ("overview", "search", "builds"):
                seen.add(cat)
                found.append(cat)

        pat2 = re.compile(r'"slug"\s*:\s*"([a-z0-9-]+)"')
        for m in pat2.finditer(html_text):
            cat = m.group(1).strip().lower()
            if cat and len(cat) >= 3 and cat not in seen and any(
                kw in cat for kw in (
                    "currency", "fragment", "abyss", "bone", "expedition", "ore",
                    "rune", "soul", "augment", "socket", "idol", "omen", "essence",
                    "lineage", "reliquary", "breach", "ritual", "delirium", "talisman",
                    "catalyst", "emotion", "gem", "unique", "sanguar", "conqueror", "blood",
                )
            ):
                seen.add(cat)
                found.append(cat)
        if found:
            break

    print(f"[ninja:cats] discovered {len(found)} category slugs: {found}")
    return found


def verify_poe_ninja_item_url(
    league_slug: str,
    entity_type: str,
    slug: str,
    discovered_cats: list[str],
    meta_category: str = "",
    direct_url: str = "",
    cat_verify_cache: dict[str, str] | None = None,
    url_verify_cache: dict[str, bool] | None = None,
) -> str | None:
    if direct_url and direct_url.startswith("https://poe.ninja/"):
        body, code = fetch_text(direct_url, timeout=12)
        if code == 200 and body and "page not found" not in body.lower() and "<title>404" not in body.lower():
            return direct_url

    if not league_slug or not slug:
        return None

    candidates: list[str] = []

    def add_cand(c: str) -> None:
        cc = camel_to_kebab(c).strip("-").lower() if any(ch.isupper() for ch in c) else str(c).strip("-").lower()
        if cc and cc not in candidates:
            candidates.append(cc)

    if meta_category:
        add_cand(meta_category)
    if cat_verify_cache and entity_type in cat_verify_cache:
        add_cand(cat_verify_cache[entity_type])
    for hint in CAT_SLUG_HINTS.get(entity_type, []):
        add_cand(hint)
    add_cand(entity_type)

    et_low = entity_type.lower()
    for dc in discovered_cats:
        if dc.startswith("unique-"):
            continue
        if ("abyss" in et_low or "bone" in et_low) and ("abyss" in dc or "bone" in dc):
            add_cand(dc)
        elif ("expedition" in et_low or "ore" in et_low) and ("expedition" in dc or "ore" in dc):
            add_cand(dc)
        elif any(k in et_low for k in ("rune", "soul", "augment", "socket")) and any(k in dc for k in ("rune", "soul", "augment", "socket")):
            add_cand(dc)
        elif dc in (
            "currency", "fragments", "abyssal-bones", "abyss-bones", "abyss-currency",
            "expedition", "starlit-ores", "ores", "omens", "essences", "idols",
            "lineage-support-gems", "reliquary-keys",
        ):
            add_cand(dc)

    for dc in discovered_cats:
        if not dc.startswith("unique-"):
            add_cand(dc)

    if discovered_cats:
        disc_set = set(discovered_cats)
        ordered = [c for c in candidates if c in disc_set] + [c for c in candidates if c not in disc_set]
    else:
        ordered = candidates

    for cat_slug in ordered[:12]:
        url = f"https://poe.ninja/poe2/economy/{league_slug}/{cat_slug}/{slug}"
        if url_verify_cache is not None and url in url_verify_cache:
            if url_verify_cache[url]:
                return url
            continue

        body, code = fetch_text(url, timeout=12)
        ok = False
        if code == 200 and body:
            low = body.lower()
            is_404_page = (
                "<title>404" in low
                or "page not found" in low
                or "not found | poe.ninja" in low
                or "item not found" in low
                or "could not be found" in low
            )
            if not is_404_page:
                if discovered_cats:
                    ok = (cat_slug in discovered_cats) or (slug.lower() in low)
                else:
                    ok = True
        if url_verify_cache is not None:
            url_verify_cache[url] = ok
        if ok:
            if cat_verify_cache is not None:
                cat_verify_cache[entity_type] = cat_slug
            return url
        time.sleep(0.08)

    fallback_cat = ordered[0] if ordered else camel_to_kebab(entity_type)
    return f"https://poe.ninja/poe2/economy/{league_slug}/{fallback_cat}/{slug}"


# ==============================================================================
# Live poe2wiki.net tooltip fetcher (Cargo + rendered .item-box HTML + wikitext)
# ==============================================================================

def clean_wiki_markup(text: str | None) -> list[str]:
    if not text or not isinstance(text, str):
        return []
    s = html_lib.unescape(text)
    s = re.sub(r"<\s*br\s*/?\s*>", "\n", s, flags=re.IGNORECASE)
    s = re.sub(r"<\s*/\s*(?:div|p|li|tr)\s*>", "\n", s, flags=re.IGNORECASE)
    for _ in range(4):
        prev = s
        s = re.sub(r"\{\{(?:c|color)\|[^|{}]+\|([^{}]+)\}\}", r"\1", s, flags=re.IGNORECASE)
        s = re.sub(r"\{\{il\|([^|{}]+)(?:\|([^{}]+))?\}\}", lambda m: m.group(2) or m.group(1), s, flags=re.IGNORECASE)
        s = re.sub(r"\[\[[^|\[\]]+\|([^\[\]]+)\]\]", r"\1", s)
        s = re.sub(r"\[\[([^\[\]]+)\]\]", r"\1", s)
        if s == prev:
            break
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("\x27\x27\x27", "").replace("\x27\x27", "")
    lines = []
    for raw_line in s.splitlines():
        ln = re.sub(r"\s+", " ", raw_line).strip()
        if ln:
            lines.append(ln)
    return lines


class ItemBoxHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_box = False
        self.box_depth = 0
        self.done = False
        self.stack: list[tuple[str, set[str]]] = []
        self.header_lines: list[str] = []
        self.groups: list[tuple[set[str], list[str]]] = []
        self._cur_group_idx: int | None = None
        self._cur_buf: list[str] = []
        self._in_header = False
        self.icon_url: str | None = None

    def _flush_buf(self) -> None:
        if not self._cur_buf:
            return
        txt = "".join(self._cur_buf)
        self._cur_buf.clear()
        lines = [re.sub(r"\s+", " ", x).strip() for x in txt.splitlines()]
        lines = [x for x in lines if x]
        if not lines:
            return
        if self._in_header:
            self.header_lines.extend(lines)
        elif self._cur_group_idx is not None:
            self.groups[self._cur_group_idx][1].extend(lines)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.done:
            return
        attr_map = dict(attrs)
        cls_set = set((attr_map.get("class") or "").split())

        if not self.in_box:
            if "item-box" in cls_set:
                self.in_box = True
                self.box_depth = 1
                self.stack.append((tag, cls_set))
            return

        if tag == "img":
            if not self.icon_url:
                src = attr_map.get("src") or ""
                if src:
                    if src.startswith("//"):
                        self.icon_url = "https:" + src
                    elif src.startswith("/"):
                        self.icon_url = "https://www.poe2wiki.net" + src
                    elif src.startswith("http"):
                        self.icon_url = src
            return

        if tag == "br":
            self._cur_buf.append("\n")
            return

        if tag in ("hr", "meta", "link", "input", "col", "source"):
            return

        self.box_depth += 1
        self.stack.append((tag, cls_set))

        if "header" in cls_set:
            self._flush_buf()
            self._in_header = True
        elif "group" in cls_set:
            self._flush_buf()
            self._in_header = False
            self.groups.append((set(cls_set), []))
            self._cur_group_idx = len(self.groups) - 1
        elif self._cur_group_idx is not None:
            for c in cls_set:
                if c.startswith("-") or c in ("tc", "mod", "flavour", "corrupted", "help"):
                    self.groups[self._cur_group_idx][0].add(c)

    def handle_endtag(self, tag: str) -> None:
        if not self.in_box or self.done:
            return
        if tag in ("br", "img", "hr", "meta", "link", "input", "col", "source"):
            return
        if tag in ("div", "p", "li"):
            self._cur_buf.append("\n")

        self.box_depth -= 1
        popped_cls = self.stack.pop()[1] if self.stack else set()
        if "header" in popped_cls:
            self._flush_buf()
            self._in_header = False
        elif "group" in popped_cls:
            self._flush_buf()
            self._cur_group_idx = None

        if self.box_depth <= 0:
            self._flush_buf()
            self.in_box = False
            self.done = True

    def handle_data(self, data: str) -> None:
        if not self.in_box or self.done:
            return
        if self._in_header or self._cur_group_idx is not None:
            self._cur_buf.append(data)


def parse_item_box_html(page_html: str, expected_name: str = "") -> tuple[dict | None, str | None]:
    parser = ItemBoxHTMLParser()
    parser.feed(page_html or "")
    if not parser.groups and not parser.header_lines:
        return None, parser.icon_url

    base = parser.header_lines[1] if len(parser.header_lines) >= 2 else ""
    item_class = ""
    props: list[str] = []
    req = ""
    implicits: list[str] = []
    stats: list[str] = []
    flavour_lines: list[str] = []
    help_lines: list[str] = []
    has_corrupted = False
    mod_groups: list[list[str]] = []

    prop_prefixes = (
        "armour:", "evasion rating:", "energy shield:", "physical damage:",
        "elemental damage:", "chaos damage:", "critical hit chance:",
        "attacks per second:", "weapon range:", "stack size:", "limited to:",
        "cost multiplier:", "spirit:", "category:", "block chance:",
        "recovers ", "consumes ", "currently has ", "lasts ",
    )

    for g_cls, raw_lines in parser.groups:
        lines = [ln for ln in raw_lines if ln and ln.lower() != "show/hide"]
        if not lines:
            continue

        joined_low = " ".join(lines).lower()
        if "-flavour" in g_cls:
            flavour_lines.extend(lines)
            continue
        if "-help" in g_cls:
            help_lines.extend(lines)
            continue
        if len(lines) == 1 and lines[0].lower() == "corrupted":
            has_corrupted = True
            continue
        if lines[0].lower().startswith("requires"):
            req = re.sub(r"^Requires\s*:?\s*", "", " ".join(lines), flags=re.IGNORECASE).strip()
            continue

        is_mod_group = ("-mod" in g_cls or "-enchant" in g_cls or "-crafted" in g_cls) and not any(
            lines[0].lower().startswith(p) for p in prop_prefixes
        )
        if is_mod_group:
            cleaned_mg = []
            for ln in lines:
                if ln.lower() == "corrupted":
                    has_corrupted = True
                else:
                    cleaned_mg.append(ln)
            if cleaned_mg:
                mod_groups.append(cleaned_mg)
            continue

        if not item_class and not props:
            first = lines[0]
            if ":" not in first and not first.lower().startswith("requires"):
                item_class = first
                props.extend(lines[1:])
            else:
                props.extend(lines)
        elif "corrupted" in joined_low and len(lines) <= 2:
            for ln in lines:
                if ln.lower() == "corrupted":
                    has_corrupted = True
                else:
                    props.append(ln)
        else:
            if len(lines) == 1 and len(lines[0]) > 45 and ":" not in lines[0]:
                implicits.extend(lines)
            else:
                props.extend(lines)

    if len(mod_groups) >= 2:
        implicits.extend(mod_groups[0])
        for mg in mod_groups[1:]:
            stats.extend(mg)
    elif len(mod_groups) == 1:
        stats.extend(mod_groups[0])

    if not stats and help_lines:
        stats.extend(help_lines)
    elif help_lines and not implicits:
        implicits.extend(help_lines)

    if has_corrupted and not any(s.lower() == "corrupted" for s in stats):
        stats.append("Corrupted")

    meta: dict = {}
    if base and norm(base) != norm(expected_name):
        meta["base"] = base
    if item_class:
        meta["itemClass"] = item_class
    if props:
        meta["props"] = props
    if req:
        meta["req"] = req
    if implicits:
        meta["implicit"] = "\n".join(implicits)
    if stats:
        meta["stats"] = stats
    if flavour_lines:
        meta["flavour"] = " ".join(flavour_lines)

    if not any(meta.get(k) for k in ("stats", "implicit", "props")):
        return None, parser.icon_url
    return meta, parser.icon_url


def parse_cargo_item_row(row: dict, expected_name: str = "") -> dict | None:
    if not isinstance(row, dict):
        return None
    base = str(row.get("base item") or row.get("base_item") or "").strip()
    item_class = str(row.get("class") or "").strip()
    props: list[str] = []
    stack_size = str(row.get("stack size") or row.get("stack_size") or "").strip()
    if stack_size and stack_size.isdigit() and int(stack_size) > 1:
        props.append(f"Stack Size: 1 / {stack_size}")

    req_parts: list[str] = []
    rlvl = str(row.get("required level") or row.get("required_level") or "").strip()
    rstr = str(row.get("required strength") or row.get("required_strength") or "").strip()
    rdex = str(row.get("required dexterity") or row.get("required_dexterity") or "").strip()
    rint = str(row.get("required intelligence") or row.get("required_intelligence") or "").strip()
    if rlvl and rlvl.isdigit() and int(rlvl) > 0:
        req_parts.append(f"Level {rlvl}")
    if rstr and rstr.isdigit() and int(rstr) > 0:
        req_parts.append(f"{rstr} Str")
    if rdex and rdex.isdigit() and int(rdex) > 0:
        req_parts.append(f"{rdex} Dex")
    if rint and rint.isdigit() and int(rint) > 0:
        req_parts.append(f"{rint} Int")

    implicits = clean_wiki_markup(row.get("implicit stat text") or row.get("implicit_stat_text"))
    explicits = clean_wiki_markup(row.get("explicit stat text") or row.get("explicit_stat_text"))
    all_stat_lines = clean_wiki_markup(row.get("stat text") or row.get("stat_text"))
    help_lines = clean_wiki_markup(row.get("help text") or row.get("help_text"))
    flavour_lines = clean_wiki_markup(row.get("flavour text") or row.get("flavour_text"))

    stats = explicits if explicits else all_stat_lines
    if implicits and stats:
        imp_set = {x.lower() for x in implicits}
        stats = [x for x in stats if x.lower() not in imp_set]

    is_corrupted = str(row.get("is corrupted") or row.get("is_corrupted") or "").strip().lower() in ("1", "true", "yes")
    if is_corrupted and not any(s.lower() == "corrupted" for s in stats):
        stats.append("Corrupted")

    if not stats and help_lines:
        stats = help_lines
    elif not implicits and help_lines:
        implicits = help_lines

    meta: dict = {}
    if base and norm(base) != norm(expected_name):
        meta["base"] = base
    if item_class:
        meta["itemClass"] = item_class
    if props:
        meta["props"] = props
    if req_parts:
        meta["req"] = ", ".join(req_parts)
    if implicits:
        meta["implicit"] = "\n".join(implicits)
    if stats:
        meta["stats"] = stats
    if flavour_lines:
        meta["flavour"] = " ".join(flavour_lines)

    if not any(meta.get(k) for k in ("stats", "implicit", "props")):
        return None
    return meta


def parse_item_wikitext(wikitext: str, expected_name: str = "") -> dict | None:
    if not wikitext:
        return None
    m = re.search(r"\{\{\s*Item\b([\s\S]*?)\n\}\}", wikitext)
    if not m:
        return None
    body = m.group(1)
    fields: dict[str, str] = {}
    for line in body.splitlines():
        fm = re.match(r"^\s*\|\s*([a-zA-Z0-9_]+)\s*=\s*(.*)$", line)
        if fm:
            fields[fm.group(1).strip().lower()] = fm.group(2).strip()

    base = fields.get("base_item", "")
    item_class = fields.get("class_id", "") or fields.get("class", "")
    props: list[str] = []
    if fields.get("gem_tags"):
        props.append(fields["gem_tags"])
    if fields.get("stack_size") and fields["stack_size"].isdigit() and int(fields["stack_size"]) > 1:
        props.append(f"Stack Size: 1 / {fields['stack_size']}")

    req_parts: list[str] = []
    for k, lbl in (
        ("required_level", "Level"),
        ("required_strength", "Str"),
        ("required_dexterity", "Dex"),
        ("required_intelligence", "Int"),
    ):
        v = fields.get(k, "")
        if v.isdigit() and int(v) > 0:
            req_parts.append(f"Level {v}" if lbl == "Level" else f"{v} {lbl}")

    implicits: list[str] = []
    for i in range(1, 8):
        if fields.get(f"implicit{i}_text"):
            implicits.extend(clean_wiki_markup(fields[f"implicit{i}_text"]))
    if fields.get("gem_description"):
        implicits.extend(clean_wiki_markup(fields["gem_description"]))

    stats: list[str] = []
    for i in range(1, 15):
        if fields.get(f"explicit{i}_text"):
            stats.extend(clean_wiki_markup(fields[f"explicit{i}_text"]))
    if not stats and fields.get("stat_text"):
        stats.extend(clean_wiki_markup(fields["stat_text"]))
    if not stats and fields.get("help_text"):
        stats.extend(clean_wiki_markup(fields["help_text"]))
    if fields.get("is_corrupted", "").lower() in ("1", "true", "yes"):
        if not any(s.lower() == "corrupted" for s in stats):
            stats.append("Corrupted")

    flavour = " ".join(clean_wiki_markup(fields.get("flavour_text")))

    meta: dict = {}
    if base and norm(base) != norm(expected_name):
        meta["base"] = base
    if item_class:
        meta["itemClass"] = item_class
    if props:
        meta["props"] = props
    if req_parts:
        meta["req"] = ", ".join(req_parts)
    if implicits:
        meta["implicit"] = "\n".join(implicits)
    if stats:
        meta["stats"] = stats
    if flavour:
        meta["flavour"] = flavour

    if not any(meta.get(k) for k in ("stats", "implicit", "props")):
        return None
    return meta


def is_valid_tooltip(meta: dict | None) -> bool:
    if not isinstance(meta, dict):
        return False
    return bool(meta.get("stats") or meta.get("implicit") or meta.get("props"))


def fetch_wiki_tooltips(prev_tooltips: dict, icons: dict[str, str]) -> dict[str, dict]:
    tooltips: dict[str, dict] = {
        k: v for k, v in (prev_tooltips or {}).items()
        if k in WIKI_TOOLTIP_TITLES and is_valid_tooltip(v)
    }
    if not ENABLE_WIKI_TOOLTIPS:
        return tooltips

    missing = {
        k: title for k, title in WIKI_TOOLTIP_TITLES.items()
        if REFRESH_TOOLTIPS or k not in tooltips
    }
    if not missing:
        return tooltips

    api_base = None
    for cand in WIKI_API_URLS:
        probe_url = f"{cand}?action=query&meta=siteinfo&format=json"
        res, code, _ = fetch_json(probe_url, is_wiki=True)
        if code == 200 and isinstance(res, dict) and "query" in res:
            api_base = cand
            break
    if not api_base:
        print("WARNING: poe2wiki.net MediaWiki API unreachable; keeping cached tooltips")
        return tooltips

    print(f"[wiki] syncing tooltips for {len(missing)} items via {api_base}")

    missing_items = list(missing.items())
    cargo_field_sets = [
        "name,base_item,class,required_level,required_strength,required_dexterity,required_intelligence,implicit_stat_text,explicit_stat_text,stat_text,flavour_text,help_text,stack_size,is_corrupted",
        "name,base_item,class,required_level,required_strength,required_dexterity,required_intelligence,stat_text,flavour_text,help_text,stack_size,is_corrupted",
    ]
    working_fields = cargo_field_sets[0]
    for i in range(0, len(missing_items), 20):
        batch = missing_items[i:i + 20]
        where_sql = " OR ".join(f'name="{title.replace(chr(34), "")}"' for _, title in batch)
        data = None
        for fset in (working_fields, cargo_field_sets[1]):
            params = urllib.parse.urlencode({
                "action": "cargoquery",
                "tables": "items",
                "fields": fset,
                "where": where_sql,
                "limit": "50",
                "format": "json",
            })
            res, code, _ = fetch_json(f"{api_base}?{params}", is_wiki=True)
            if code == 200 and isinstance(res, dict) and isinstance(res.get("cargoquery"), list):
                data = res["cargoquery"]
                working_fields = fset
                break
        if not data:
            continue

        by_norm_name: dict[str, dict] = {}
        for entry in data:
            row = entry.get("title") if isinstance(entry, dict) else None
            if isinstance(row, dict) and row.get("name"):
                by_norm_name[norm(row["name"])] = row

        for item_id, title in batch:
            row = by_norm_name.get(norm(title))
            if not row:
                continue
            parsed = parse_cargo_item_row(row, expected_name=title)
            if parsed:
                tooltips[item_id] = parsed
                print(f"[wiki:cargo:{item_id}] {title} ({len(parsed.get('stats', []))} mods)")
        time.sleep(0.2)

    for item_id, title in missing_items:
        cur = tooltips.get(item_id)
        if cur and cur.get("props") and cur.get("stats") and item_id in icons:
            continue
        params = urllib.parse.urlencode({
            "action": "parse",
            "page": title,
            "prop": "text",
            "section": "0",
            "redirects": "1",
            "format": "json",
            "formatversion": "2",
        })
        res, code, _ = fetch_json(f"{api_base}?{params}", is_wiki=True)
        page_html = ""
        if code == 200 and isinstance(res, dict) and isinstance(res.get("parse"), dict):
            page_html = str(res["parse"].get("text") or "")

        if page_html:
            parsed, wiki_icon = parse_item_box_html(page_html, expected_name=title)
            if wiki_icon and item_id not in icons:
                icons[item_id] = wiki_icon
            if parsed:
                if not cur or len(parsed.get("stats", [])) >= len(cur.get("stats", [])):
                    tooltips[item_id] = parsed
                elif parsed.get("props") and not cur.get("props"):
                    cur["props"] = parsed["props"]
                print(f"[wiki:html:{item_id}] {title} ({len(tooltips[item_id].get('stats', []))} mods)")
        time.sleep(0.15)

    still_missing = [(k, title) for k, title in missing_items if k not in tooltips]
    for i in range(0, len(still_missing), 40):
        batch = still_missing[i:i + 40]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "revisions",
            "rvprop": "content",
            "rvslots": "main",
            "redirects": "1",
            "format": "json",
            "formatversion": "2",
            "titles": "|".join(title for _, title in batch),
        })
        res, code, _ = fetch_json(f"{api_base}?{params}", is_wiki=True)
        pages = res.get("query", {}).get("pages", []) if isinstance(res, dict) else []
        by_title: dict[str, str] = {}
        for pg in pages:
            if not isinstance(pg, dict) or pg.get("missing"):
                continue
            revs = pg.get("revisions") or []
            if revs and isinstance(revs[0], dict):
                slots = revs[0].get("slots", {})
                content = slots.get("main", {}).get("content", "") if isinstance(slots, dict) else ""
                if content:
                    by_title[norm(pg.get("title") or "")] = content

        for item_id, title in batch:
            wt = by_title.get(norm(title))
            if not wt:
                continue
            parsed = parse_item_wikitext(wt, expected_name=title)
            if parsed:
                tooltips[item_id] = parsed
                print(f"[wiki:wt:{item_id}] {title} ({len(parsed.get('stats', []))} mods)")

    return tooltips


# ==============================================================================
# Trade2 Stat Resolvers (Controlled Metamorphosis + Darkness Enthroned + Morior!)
# ==============================================================================

def resolve_cm_ring_stats(stats_payload: dict | list | None) -> dict[str, str]:
    resolved: dict[str, str] = {}
    if not isinstance(stats_payload, dict) or not isinstance(stats_payload.get("result"), list):
        return resolved

    ring_keys = (
        ("very large", "very large"),
        ("medium-large", "medium-large"),
        ("medium large", "medium-large"),
        ("very small", "very small"),
        ("massive", "massive"),
        ("large", "large"),
        ("medium", "medium"),
        ("small", "small"),
    )

    def match_ring_label(text: str) -> str | None:
        t = str(text or "").lower().strip()
        for needle, canonical in ring_keys:
            if needle in t:
                return canonical
        return None

    for group in stats_payload["result"]:
        if not isinstance(group, dict) or not isinstance(group.get("entries"), list):
            continue
        for entry in group["entries"]:
            if not isinstance(entry, dict):
                continue
            eid = str(entry.get("id") or "")
            if not eid.startswith("explicit.stat_3642528642"):
                continue

            if "|" in eid:
                label = match_ring_label(entry.get("text") or "")
                if label and label not in resolved:
                    resolved[label] = eid
            else:
                opt_box = entry.get("option")
                opts = opt_box.get("options") if isinstance(opt_box, dict) else None
                if isinstance(opts, list):
                    for opt in opts:
                        if not isinstance(opt, dict):
                            continue
                        oid = opt.get("id")
                        label = match_ring_label(opt.get("text") or "")
                        if oid is not None and label and label not in resolved:
                            resolved[label] = f"explicit.stat_3642528642|{oid}"

    return resolved


def _extract_slot_label(text: str) -> str | None:
    t = str(text or "").strip()
    patterns = (
        rf"(?:into|in|of|for|from|as|to)\s+(?:an?\s+)?({SLOT_WORDS_RE})\b",
        rf"apply\s+(?:their|its)\s+({SLOT_WORDS_RE})\s+effects?",
        rf"\b({SLOT_WORDS_RE})\b",
    )
    for pat in patterns:
        m = re.search(pat, t, flags=re.IGNORECASE)
        if m:
            return m.group(1).strip().title()
    return None


def _split_anchor_template(text: str) -> tuple[str, str] | None:
    tl = str(text or "").strip().lower()
    if not tl:
        return None
    m = re.search(r"\b(?:an?\s+)?body\s+armours?\b", tl) or re.search(
        rf"\b(?:an?\s+)?({SLOT_WORDS_RE})\b", tl, flags=re.IGNORECASE
    )
    if not m:
        return None
    prefix = re.sub(r"(?:^|\s)an?\s+$", " ", tl[:m.start()])
    suffix = tl[m.end():]
    if len(prefix.strip()) < 8 and len(suffix.strip()) < 8:
        return None
    return prefix, suffix


def _match_template_slot(text: str, prefix: str, suffix: str) -> str | None:
    t = str(text or "").strip()
    tl = t.lower()
    if not tl.startswith(prefix):
        return None
    if suffix and not tl.endswith(suffix):
        return None
    end_idx = len(t) - len(suffix) if suffix else len(t)
    if end_idx <= len(prefix):
        return None
    raw_slot = t[len(prefix):end_idx].strip()
    raw_slot = re.sub(r"^(?:an?)\s+", "", raw_slot, flags=re.IGNORECASE).strip(" .,:;")
    if not raw_slot or len(raw_slot) > 36 or "#" in raw_slot or "\n" in raw_slot:
        return None
    return raw_slot


def resolve_darkness_enthroned_stats(
    stats_payload: dict | list | None,
    sample_explicit_mods: list[str] | None = None,
) -> tuple[str | None, list[dict]]:
    effect_stat_id: str | None = None
    slot_map: dict[str, dict] = {}
    if not isinstance(stats_payload, dict) or not isinstance(stats_payload.get("result"), list):
        return DARKNESS_EFFECT_STAT_ID, []

    all_explicit: list[dict] = []
    all_other: list[dict] = []
    for group in stats_payload["result"]:
        if not isinstance(group, dict) or not isinstance(group.get("entries"), list):
            continue
        gid = str(group.get("id") or "").lower()
        for entry in group["entries"]:
            if not isinstance(entry, dict):
                continue
            eid = str(entry.get("id") or "")
            if eid.startswith("explicit.") or gid == "explicit":
                all_explicit.append(entry)
            elif gid in ("implicit", "enchant", "desecrated", "fractured") or eid.startswith(("implicit.", "enchant.", "desecrated.")):
                all_other.append(entry)

    for entry in all_explicit + all_other:
        if str(entry.get("id") or "") == DARKNESS_EFFECT_STAT_ID:
            effect_stat_id = DARKNESS_EFFECT_STAT_ID
            print(f"[darkness:effect] exact canonical {effect_stat_id}: {entry.get('text')!r}")
            break

    if not effect_stat_id:
        cands: list[tuple[int, str, str]] = []
        for entry in all_explicit + all_other:
            eid = str(entry.get("id") or "")
            text = str(entry.get("text") or "").strip()
            tl = text.lower()
            if "|" in eid:
                continue
            if "socketed" in tl and "effect" in tl and ("augment" in tl or "item" in tl):
                score = 0
                if "effect of socketed augment items" in tl:
                    score += 100
                elif "effect of socketed augment" in tl:
                    score += 80
                elif "effect of socketed items" in tl:
                    score += 55
                if any(bad in tl for bad in ("gem", "abyss", "jewel", "skill")):
                    score -= 60
                if "#" in tl:
                    score += 10
                if score >= 50:
                    cands.append((score, eid, text))
        if cands:
            cands.sort(key=lambda x: (-x[0], len(x[2])))
            effect_stat_id = cands[0][1]
            print(f"[darkness:effect] matched {effect_stat_id}: {cands[0][2]!r}")
        else:
            effect_stat_id = DARKNESS_EFFECT_STAT_ID
            print(f"[darkness:effect] fallback canonical {effect_stat_id}")

    def register_variant(stat_id: str, label_raw: str, mod_text: str) -> None:
        clean_lbl = str(label_raw or "").strip().rstrip(".")
        if not clean_lbl or len(clean_lbl) > 36:
            return
        nk = norm(clean_lbl)
        if not nk or nk in ("item", "items", "augment", "augments", "rune", "runes"):
            return
        vid = f"de_{nk.replace('-', '_')}"
        if vid not in slot_map:
            slot_map[vid] = {
                "id": vid,
                "cls": darkness_slot_cls(clean_lbl),
                "label": clean_lbl,
                "modStat": mod_text,
                "stat_id": stat_id,
            }

    templates: list[tuple[str, str]] = []
    anchor_entry = None
    for entry in all_explicit + all_other:
        if str(entry.get("id") or "") == DARKNESS_ANCHOR_SLOT_STAT_ID:
            anchor_entry = entry
            break

    if anchor_entry is not None:
        anchor_text = str(anchor_entry.get("text") or "").strip()
        print(f"[darkness:anchor] {DARKNESS_ANCHOR_SLOT_STAT_ID} = {anchor_text!r}")
        opt_box = anchor_entry.get("option")
        opts = opt_box.get("options") if isinstance(opt_box, dict) else None
        if isinstance(opts, list) and opts:
            for opt in opts:
                if not isinstance(opt, dict) or opt.get("id") is None:
                    continue
                olbl = str(opt.get("text") or "").strip()
                if olbl:
                    register_variant(f"{DARKNESS_ANCHOR_SLOT_STAT_ID}|{opt['id']}", olbl, anchor_text.replace("#", olbl))
        else:
            tpl = _split_anchor_template(anchor_text)
            if tpl:
                templates.append(tpl)
                print(f"[darkness:anchor_tpl] prefix={tpl[0]!r} suffix={tpl[1]!r}")

    if sample_explicit_mods:
        for mod in sample_explicit_mods:
            ml = mod.lower()
            if any(kw in ml for kw in ("as though", "as if", "count as", "grant bonuses", "gain bonuses", "bonuses as", "apply their", "apply its")):
                tpl = _split_anchor_template(mod)
                if tpl and tpl not in templates:
                    templates.append(tpl)

    if templates and not slot_map:
        for entry in all_explicit:
            eid = str(entry.get("id") or "")
            text = str(entry.get("text") or "").strip()
            if not text or "#" in text:
                continue
            for pref, suff in templates:
                slot_lbl = _match_template_slot(text, pref, suff)
                if slot_lbl:
                    register_variant(eid, slot_lbl, text)
                    break

    if not slot_map:
        strict_re = re.compile(
            r"(?:socketed|augment|rune|this item|in this).*?(?:as though|as if|count as).*?"
            r"(?:socketed\s+)?(?:into|in)\s+(?:an?\s+)?" + SLOT_WORDS_RE + r"\b",
            flags=re.IGNORECASE,
        )
        for entry in all_explicit:
            eid = str(entry.get("id") or "")
            text = str(entry.get("text") or "").strip()
            if "#" in text:
                continue
            if strict_re.search(text):
                lbl = _extract_slot_label(text)
                if lbl:
                    register_variant(eid, lbl, text)

    variants = sorted(slot_map.values(), key=lambda x: x["id"])
    return effect_stat_id, variants


def build_trade2_query(spec: dict, status_option: str = "securable") -> dict:
    misc_filters: dict = {}
    if spec.get("identified") is False:
        misc_filters["identified"] = {"option": "false"}
    elif spec.get("identified") is True:
        misc_filters["identified"] = {"option": "true"}

    if spec.get("corrupted") is False:
        misc_filters["corrupted"] = {"option": "false"}
    elif spec.get("corrupted") is True:
        misc_filters["corrupted"] = {"option": "true"}

    filters: dict = {
        "trade_filters": {
            "filters": {
                "sale_type": {"option": "priced"},
            }
        },
    }
    if misc_filters:
        filters["misc_filters"] = {"filters": misc_filters}

    if spec.get("ilvl_min"):
        filters["type_filters"] = {
            "filters": {
                "ilvl": {"min": int(spec["ilvl_min"])},
            }
        }

    s_min = spec.get("sockets_min")
    s_max = spec.get("sockets_max")
    if s_min is not None or s_max is not None:
        sf = spec.get("socket_filter") if isinstance(spec.get("socket_filter"), dict) else MORIOR_DEFAULT_SOCKET_FILTER
        s_grp = str(sf.get("group") or "equipment_filters")
        s_id = str(sf.get("id") or "rune_sockets")
        s_val: dict = {}
        if s_min is not None:
            s_val["min"] = int(s_min)
        if s_max is not None:
            s_val["max"] = int(s_max)
        filters.setdefault(s_grp, {"filters": {}})["filters"][s_id] = s_val

    stats_filters = list(spec.get("stats_filters") or [])
    query_body: dict = {
        "status": {"option": status_option},
        "stats": [{"type": "and", "filters": stats_filters}],
        "filters": filters,
    }
    if spec.get("name"):
        query_body["name"] = spec["name"]
    if spec.get("type"):
        query_body["type"] = spec["type"]

    return {
        "query": query_body,
        "sort": {"price": "asc"},
    }


def compute_robust_div_price(
    listings: list[dict],
    div_per_currency: dict[str, float],
    rare_mode: bool = False,
) -> tuple[float | None, int, str | None]:
    seen_sellers: set[str] = set()
    div_values: list[float] = []
    icon_url: str | None = None

    for entry in listings:
        if not isinstance(entry, dict):
            continue
        if not icon_url and isinstance(entry.get("item"), dict):
            icon_url = normalize_icon_url(entry["item"].get("icon"))

        listing = entry.get("listing")
        if not isinstance(listing, dict):
            continue
        price = listing.get("price")
        if not isinstance(price, dict):
            continue

        amount = price.get("amount")
        curr = norm(price.get("currency") or "")
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            continue

        rate_div = div_per_currency.get(curr)
        if not rate_div or rate_div <= 0:
            continue

        account = listing.get("account")
        seller = str(account.get("name") or "").strip().lower() if isinstance(account, dict) else ""
        if seller:
            if seller in seen_sellers:
                continue
            seen_sellers.add(seller)

        div_values.append(float(amount) * rate_div)

    if not div_values:
        return None, 0, icon_url

    div_values.sort()
    n = len(div_values)
    if rare_mode:
        # Gentle anti-pricefix for rare variants / Morior combos:
        # drop at most 1 obvious lowball (<75% of 2nd cheapest) instead of skipping 2 listings
        if n >= 4:
            if div_values[0] < 0.75 * div_values[1]:
                sample = div_values[1:min(n, 4)]
            else:
                sample = div_values[:3]
        else:
            sample = div_values
    else:
        if n >= 6:
            sample = div_values[2:7]
        elif n >= 4:
            sample = div_values[1:min(n, 6)]
        else:
            sample = div_values

    return float(statistics.median(sample)), n, icon_url


def query_trade2_once(
    league: str,
    spec: dict,
    div_rate: float,
    div_per_currency: dict[str, float],
    mode: str,
    allow_online_fallback: bool = True,
) -> tuple[dict | None, str, bool, str | None]:
    q_league = urllib.parse.quote(league, safe="")
    search_url = f"{TRADE2_BASE_URL}/api/trade2/search/poe2/{q_league}"
    is_rare_variant = mode in ("variant", "darkness80", "any_corrupt") or mode.startswith("mor_")

    statuses = ("securable", "online") if allow_online_fallback else ("securable",)
    for status_opt in statuses:
        payload = build_trade2_query(spec, status_option=status_opt)
        search_res, status_code, rl_wait = fetch_json(search_url, data=payload, is_trade2=True)
        time.sleep(max(TRADE2_DELAY_SEC, rl_wait))

        if status_code == 403:
            return None, "trade2:blocked_403", True, None
        if status_code != 200 or not isinstance(search_res, dict):
            return None, f"trade2:err_{status_code}", False, None

        query_id = search_res.get("id")
        result_ids = search_res.get("result")
        if not query_id or not isinstance(result_ids, list) or not result_ids:
            continue

        batch = [str(x) for x in result_ids[:10] if x]
        if not batch:
            continue

        fetch_url = (
            f"{TRADE2_BASE_URL}/api/trade2/fetch/{','.join(batch)}"
            f"?query={urllib.parse.quote(str(query_id), safe='')}&realm=poe2"
        )
        fetch_res, fetch_code, rl_wait2 = fetch_json(fetch_url, is_trade2=True)
        time.sleep(max(TRADE2_DELAY_SEC, rl_wait2))

        if fetch_code == 403:
            return None, "trade2:blocked_403", True, None
        if fetch_code != 200 or not isinstance(fetch_res, dict) or not isinstance(fetch_res.get("result"), list):
            return None, f"trade2:fetch_err_{fetch_code}", False, None

        div_val, used_n, icon_url = compute_robust_div_price(
            fetch_res["result"], div_per_currency, rare_mode=is_rare_variant
        )
        if div_val is not None and div_val > 0:
            chaos_val = div_val * div_rate
            tag = f"trade2:{mode}:{status_opt}:n={used_n}"
            return format_price(div_val, chaos_val), tag, False, icon_url

    return None, "", False, None


def sample_darkness_explicit_mods(league: str, resolved_spec: dict) -> list[str]:
    q_league = urllib.parse.quote(league, safe="")
    search_url = f"{TRADE2_BASE_URL}/api/trade2/search/poe2/{q_league}"
    probe_spec = {
        "name": resolved_spec.get("name") or "Darkness Enthroned",
        "type": resolved_spec.get("type"),
        "identified": True,
        "corrupted": False,
        "stats_filters": [],
    }
    res, code, rl_wait = fetch_json(search_url, data=build_trade2_query(probe_spec, status_option="online"), is_trade2=True)
    time.sleep(max(TRADE2_DELAY_SEC, rl_wait))
    if code != 200 or not isinstance(res, dict) or not res.get("result"):
        return []
    qid = res.get("id")
    batch = [str(x) for x in res["result"][:10] if x]
    if not qid or not batch:
        return []
    furl = f"{TRADE2_BASE_URL}/api/trade2/fetch/{','.join(batch)}?query={urllib.parse.quote(str(qid), safe='')}&realm=poe2"
    fres, fcode, rl_wait2 = fetch_json(furl, is_trade2=True)
    time.sleep(max(TRADE2_DELAY_SEC, rl_wait2))
    if fcode != 200 or not isinstance(fres, dict):
        return []
    mods: list[str] = []
    for entry in fres.get("result") or []:
        item = entry.get("item") if isinstance(entry, dict) else None
        if not isinstance(item, dict):
            continue
        for field in ("explicitMods", "implicitMods", "enchantMods", "desecratedMods"):
            arr = item.get(field)
            if isinstance(arr, list):
                for m in arr:
                    if isinstance(m, str) and m.strip() and m not in mods:
                        mods.append(m.strip())
    if mods:
        print(f"[darkness:sample_mods] {mods}")
    return mods


def fetch_trade2_item_price(
    league: str,
    spec: dict,
    div_rate: float,
    div_per_currency: dict[str, float],
    default_mode: str = "clean",
) -> tuple[dict | None, str, bool, str | None]:
    mode = "unid" if spec.get("identified") is False else default_mode
    fmt, tag, blocked, icon_url = query_trade2_once(
        league, spec, div_rate, div_per_currency, mode=mode, allow_online_fallback=True
    )
    if blocked or fmt or tag.startswith("trade2:err_") or tag.startswith("trade2:fetch_err_"):
        return fmt, tag, blocked, icon_url

    if spec.get("identified") is False and spec.get("fallback_clean"):
        clean_spec = {**spec, "identified": None, "corrupted": False}
        return query_trade2_once(
            league, clean_spec, div_rate, div_per_currency, mode="clean_fallback", allow_online_fallback=False
        )

    if spec.get("corrupted") is False and spec.get("fallback_any_corrupt"):
        any_spec = {**spec, "corrupted": None}
        return query_trade2_once(
            league, any_spec, div_rate, div_per_currency, mode="any_corrupt", allow_online_fallback=True
        )

    return None, "", False, None


# ==============================================================================
# Strict exact matching on poe.ninja (+ stash item/currency fallback!)
# ==============================================================================

def match_exchange_row(row: dict, alias_norms: set[str], meta: dict) -> bool:
    candidates = [
        row.get("id"),
        row.get("name"),
        row.get("currencyTypeName"),
        row.get("detailsId"),
        meta.get("name"),
        meta.get("id"),
        meta.get("detailsId"),
    ]
    for raw in candidates:
        n = norm(raw)
        if n and n in alias_norms:
            return True
    return False


def match_stash_row(row: dict, alias_norms: set[str]) -> bool:
    for field in ("name", "currencyTypeName", "baseType", "detailsId"):
        val = row.get(field)
        if val and norm(val) in alias_norms:
            return True
    return False


def stash_sort_key(entry: tuple[dict, str, dict[str, float], str]) -> tuple:
    row, _, _, _ = entry
    base = str(row.get("baseType") or "").lower()
    is_foil = 1 if row.get("itemClass") == 9 else 0
    is_corrupted = 1 if row.get("corrupted") else 0
    is_special = 1 if ("runemastered" in base or row.get("mutatedModifiers")) else 0
    listings = int(row.get("listingCount") or 0)
    return (is_foil, is_corrupted, is_special, -listings)


def find_price(
    aliases: list[str],
    exchange_entries: list[tuple[dict, str, dict[str, float], str, dict]],
    stash_entries: list[tuple[dict, str, dict[str, float], str]],
    div_rate: float,
    league_slug: str,
    item_kind: str = "any",
    discovered_cats: list[str] | None = None,
    cat_verify_cache: dict[str, str] | None = None,
    url_verify_cache: dict[str, bool] | None = None,
    allow_any_stash_if_strict_miss: bool = False,
) -> tuple[dict | None, str, str | None, dict | None]:
    alias_norms = {norm(a) for a in aliases if norm(a)}

    if item_kind in ("exchange", "ninja_all", "any"):
        for row, primary, rates, entity_type, meta in exchange_entries:
            if match_exchange_row(row, alias_norms, meta):
                pair = row_to_div_and_chaos(row, primary, div_rate, rates)
                if pair:
                    icon = normalize_icon_url(
                        row.get("image") or row.get("icon") or meta.get("image") or meta.get("icon")
                    )
                    slug = str(meta.get("detailsId") or row.get("detailsId") or row.get("id") or "").strip()
                    meta_cat = str(meta.get("category") or row.get("category") or "").strip()
                    direct_url = str(meta.get("url") or row.get("url") or "").strip()
                    verified_url = verify_poe_ninja_item_url(
                        league_slug,
                        entity_type,
                        slug,
                        discovered_cats or [],
                        meta_category=meta_cat,
                        direct_url=direct_url,
                        cat_verify_cache=cat_verify_cache,
                        url_verify_cache=url_verify_cache,
                    )
                    link_obj = {"url": verified_url, "label": "Ninja"} if verified_url else None
                    return (
                        format_price(pair[0], pair[1]),
                        f"exchange:{entity_type}:{row.get('id') or row.get('name') or row.get('currencyTypeName')}",
                        icon,
                        link_obj,
                    )

    if item_kind in ("unique", "ninja_all", "any"):
        matched_stash = [
            (row, primary, rates, entity_type)
            for row, primary, rates, entity_type in stash_entries
            if (item_kind != "unique" or entity_type.startswith("Unique"))
            and (item_kind != "ninja_all" or allow_any_stash_if_strict_miss or not entity_type.startswith("Unique"))
            and match_stash_row(row, alias_norms)
        ]
        if item_kind == "ninja_all" and allow_any_stash_if_strict_miss and matched_stash:
            non_u = [x for x in matched_stash if not x[3].startswith("Unique")]
            if non_u:
                matched_stash = non_u

        if matched_stash:
            matched_stash.sort(key=stash_sort_key)
            best_row, best_primary, best_rates, best_type = matched_stash[0]
            pair = row_to_div_and_chaos(best_row, best_primary, div_rate, best_rates)
            if pair:
                icon = normalize_icon_url(best_row.get("icon") or best_row.get("image"))
                link_obj = None
                if item_kind != "unique":
                    slug = norm(str(best_row.get("detailsId") or best_row.get("name") or best_row.get("currencyTypeName") or ""))
                    if slug:
                        verified_url = verify_poe_ninja_item_url(
                            league_slug,
                            best_type,
                            slug,
                            discovered_cats or [],
                            cat_verify_cache=cat_verify_cache,
                            url_verify_cache=url_verify_cache,
                        )
                        if verified_url:
                            link_obj = {"url": verified_url, "label": "Ninja"}
                return (
                    format_price(pair[0], pair[1]),
                    f"stash:{best_type}:{best_row.get('detailsId') or best_row.get('name') or best_row.get('currencyTypeName')}",
                    icon,
                    link_obj,
                )

    return None, "", None, None


def log_near_misses(
    item_id: str,
    display_name: str,
    exchange_entries: list[tuple[dict, str, dict[str, float], str, dict]],
    stash_entries: list[tuple[dict, str, dict[str, float], str]],
) -> None:
    tokens = {tok for tok in norm(display_name).split("-") if len(tok) >= 3 and tok not in ("the", "and", "for", "with")}
    if not tokens:
        return
    hits: list[tuple[int, str]] = []
    seen = set()
    for row, _, _, etype, meta in exchange_entries:
        cand = str(meta.get("name") or row.get("name") or row.get("currencyTypeName") or row.get("id") or "")
        cn = norm(cand)
        if not cn:
            continue
        score = sum(1 for t in tokens if t in cn)
        if score >= 1 and (etype, cn) not in seen:
            seen.add((etype, cn))
            hits.append((score, f"exchange:{etype}:{cand} (id={row.get('id')}, detailsId={meta.get('detailsId')})"))
    for row, _, _, etype in stash_entries:
        cand = str(row.get("name") or row.get("currencyTypeName") or row.get("baseType") or "")
        cn = norm(cand)
        if not cn:
            continue
        score = sum(1 for t in tokens if t in cn)
        if score >= 1 and (etype, cn) not in seen:
            seen.add((etype, cn))
            hits.append((score, f"stash:{etype}:{cand} (detailsId={row.get('detailsId')})"))
    hits.sort(key=lambda x: (-x[0], x[1]))
    top = [h[1] for h in hits[:8]]
    print(f"[MISS:{item_id}] '{display_name}' not found on poe.ninja! Closest: {top}")


def fetch_poe_ninja_snapshot(prev_div: float | None, currency_only: bool = False) -> dict:
    matched_league: str | None = None
    exchange_entries: list[tuple[dict, str, dict[str, float], str, dict]] = []
    stash_entries: list[tuple[dict, str, dict[str, float], str]] = []
    currency_core_primary = "divine"
    currency_core_rates: dict[str, float] = {}
    all_core_rates: dict[str, float] = {}
    exchange_by_id: dict[str, tuple[dict, str, dict[str, float]]] = {}
    discovered_cats: list[str] = []

    ex_types = ["Currency"] if currency_only else list(EXCHANGE_TYPES)
    st_types = [] if currency_only else list(STASH_ITEM_TYPES)
    sc_types = [] if currency_only else list(STASH_CURRENCY_TYPES)

    for league in LEAGUE_CANDIDATES:
        q_league = urllib.parse.quote_plus(league)
        league_slug = league_to_ninja_slug(league)
        got_any = False

        if not currency_only:
            discovered_cats = discover_poe_ninja_categories(league_slug)
            for dc in discovered_cats:
                pascal = slug_to_pascal(dc)
                if pascal and pascal not in ex_types and not dc.startswith("unique-"):
                    ex_types.append(pascal)

        loaded_ex_counts: dict[str, int] = {}
        seen_ex_keys: set[str] = set()
        for entity_type in ex_types:
            url = (
                "https://poe.ninja/poe2/api/economy/exchange/current/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data, _, _ = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            if entity_type == "Currency":
                currency_core_primary = primary or "divine"
                currency_core_rates.update(rates)
            for k, v in rates.items():
                all_core_rates.setdefault(k, v)

            id_to_meta: dict[str, dict] = {}
            if isinstance(data, dict) and isinstance(data.get("items"), list):
                for meta in data["items"]:
                    if not isinstance(meta, dict):
                        continue
                    for mk in (meta.get("id"), meta.get("detailsId"), meta.get("name")):
                        if mk:
                            id_to_meta[str(mk)] = meta
                            id_to_meta[norm(str(mk))] = meta

            added = 0
            for row in lines:
                mid = str(row.get("id") or row.get("detailsId") or row.get("name") or "")
                meta = id_to_meta.get(mid) or id_to_meta.get(norm(mid)) or {}
                dedup = f"{entity_type}|{mid}|{meta.get('detailsId') or ''}"
                if dedup in seen_ex_keys:
                    continue
                seen_ex_keys.add(dedup)
                exchange_entries.append((row, primary, rates, entity_type, meta))
                added += 1
                rid = norm(row.get("id") or row.get("name") or row.get("currencyTypeName"))
                if rid and rid not in exchange_by_id:
                    exchange_by_id[rid] = (row, primary, rates)
            if added:
                loaded_ex_counts[entity_type] = added

        loaded_st_counts: dict[str, int] = {}
        seen_stash_ids: set[str] = set()
        for entity_type in st_types:
            url = (
                "https://poe.ninja/poe2/api/economy/stash/current/item/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data, _, _ = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            for k, v in rates.items():
                all_core_rates.setdefault(k, v)

            added = 0
            for row in lines:
                dedup_key = f"item|{entity_type}|{row.get('id')}|{row.get('detailsId')}|{row.get('corrupted')}"
                if dedup_key not in seen_stash_ids:
                    seen_stash_ids.add(dedup_key)
                    stash_entries.append((row, primary, rates, entity_type))
                    added += 1
            if added:
                loaded_st_counts[entity_type] = added

        for entity_type in sc_types:
            url = (
                "https://poe.ninja/poe2/api/economy/stash/current/currency/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data, _, _ = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            name_to_detail: dict[str, dict] = {}
            if isinstance(data, dict) and isinstance(data.get("currencyDetails"), list):
                for det in data["currencyDetails"]:
                    if isinstance(det, dict) and det.get("name"):
                        name_to_detail[norm(str(det["name"]))] = det

            added = 0
            for row in lines:
                cname = str(row.get("currencyTypeName") or row.get("name") or "")
                det = name_to_detail.get(norm(cname)) or {}
                enriched = dict(row)
                if det.get("icon") and not enriched.get("icon"):
                    enriched["icon"] = det["icon"]
                if det.get("tradeId") and not enriched.get("detailsId"):
                    enriched["detailsId"] = norm(cname)
                dedup_key = f"curr|{entity_type}|{enriched.get('detailsId')}|{cname}"
                if dedup_key not in seen_stash_ids:
                    seen_stash_ids.add(dedup_key)
                    stash_entries.append((enriched, primary or "chaos", rates, entity_type))
                    added += 1
            if added:
                loaded_st_counts[f"curr:{entity_type}"] = added

        if got_any:
            matched_league = league
            if not currency_only:
                print(f"[ninja:exchange:{league}] {loaded_ex_counts}")
                print(f"[ninja:stash:{league}] {loaded_st_counts}")
            break

    eff_rates = currency_core_rates if currency_core_rates else all_core_rates
    live_div_rate: float | None = None
    if "chaos" in eff_rates and eff_rates["chaos"] > 1.0:
        live_div_rate = eff_rates["chaos"]
    elif "chaos" in exchange_by_id:
        chaos_row, _, _ = exchange_by_id["chaos"]
        raw_c = pick_number(chaos_row, ("primaryValue", "value"))
        if raw_c and 0 < raw_c < 1.0:
            live_div_rate = 1.0 / raw_c

    if live_div_rate and live_div_rate > 1.0:
        div_rate = round(live_div_rate, 2)
    elif prev_div and prev_div > 1.0:
        div_rate = round(prev_div, 2)
        print("WARNING: live divRate not found, keeping previous value")
    else:
        print("ERROR: no live or previous divRate available; skipping write")
        sys.exit(1)

    active_league = matched_league or LEAGUE_CANDIDATES[0]
    div_per_currency = build_div_per_currency(div_rate, currency_core_primary, eff_rates, exchange_by_id)
    return {
        "league": active_league,
        "league_slug": league_to_ninja_slug(active_league),
        "div_rate": div_rate,
        "div_per_currency": div_per_currency,
        "exchange_entries": exchange_entries,
        "stash_entries": stash_entries,
        "discovered_cats": discovered_cats,
    }


def run_darkness_shard(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    shard: str,
) -> dict:
    prices: dict[str, dict] = {}
    price_sources: dict[str, str] = {}
    variant_prices: dict[str, dict] = {}
    variant_sources: dict[str, str] = {}
    variant_links: dict[str, str] = {}
    item_variants: dict[str, list[dict]] = {}
    item_links: dict[str, dict] = {}
    icons: dict[str, str] = {}

    if not ENABLE_TRADE2:
        return {
            "shard": shard,
            "prices": prices, "priceSources": price_sources,
            "variantPrices": variant_prices, "variantPriceSources": variant_sources,
            "variantLinks": variant_links, "itemVariants": item_variants,
            "itemLinks": item_links, "icons": icons, "morior": {},
            "trade2_matched": 0, "trade2_unid_matched": 0, "trade2_total": 0,
            "variant_matched": 0, "variant_total": 0,
        }

    catalog = fetch_trade2_item_catalog()
    base_spec = resolve_spec_with_catalog({"name": "Darkness Enthroned"}, catalog)
    item_links["k4"] = {
        "url": build_trade2_web_url(
            active_league,
            name=base_spec.get("name"),
            item_type=base_spec.get("type"),
            identified=False,
        ),
        "label": "Trade",
    }

    stats_res, stats_code, _ = fetch_json(f"{TRADE2_BASE_URL}/api/trade2/data/stats", is_trade2=True)
    if stats_code != 200 or not stats_res:
        print(f"WARNING: failed to fetch Trade2 stats API for Darkness Enthroned (code={stats_code})")
        return {
            "shard": shard,
            "prices": prices, "priceSources": price_sources,
            "variantPrices": variant_prices, "variantPriceSources": variant_sources,
            "variantLinks": variant_links, "itemVariants": item_variants,
            "itemLinks": item_links, "icons": icons, "morior": {},
            "trade2_matched": 0, "trade2_unid_matched": 0, "trade2_total": 0,
            "variant_matched": 0, "variant_total": 0,
        }

    effect_stat_id, slot_variants = resolve_darkness_enthroned_stats(stats_res)
    if len(slot_variants) < 3:
        sample_mods = sample_darkness_explicit_mods(active_league, base_spec)
        if sample_mods:
            eff2, slots2 = resolve_darkness_enthroned_stats(stats_res, sample_explicit_mods=sample_mods)
            effect_stat_id = effect_stat_id or eff2
            if len(slots2) > len(slot_variants):
                slot_variants = slots2

    effect_stat_id = effect_stat_id or DARKNESS_EFFECT_STAT_ID
    print(
        f"[darkness:{shard}] effect_stat={effect_stat_id} "
        f"total_variants={len(slot_variants)} -> {[v['label'] for v in slot_variants]}"
    )

    if not slot_variants:
        return {
            "shard": shard,
            "prices": prices, "priceSources": price_sources,
            "variantPrices": variant_prices, "variantPriceSources": variant_sources,
            "variantLinks": variant_links, "itemVariants": item_variants,
            "itemLinks": item_links, "icons": icons, "morior": {},
            "trade2_matched": 0, "trade2_unid_matched": 0, "trade2_total": 0,
            "variant_matched": 0, "variant_total": 0,
        }

    full_k4_list: list[dict] = []
    for v in slot_variants:
        filters = [{"id": v["stat_id"]}]
        if effect_stat_id:
            filters.append({"id": effect_stat_id, "value": {"min": DARKNESS_MIN_EFFECT_ROLL}})
        url = build_trade2_web_url(
            active_league,
            name=base_spec.get("name"),
            item_type=base_spec.get("type"),
            stats_filters=filters,
        )
        full_k4_list.append({
            "id": v["id"],
            "cls": v["cls"],
            "label": f"{v['label']} ({DARKNESS_MIN_EFFECT_ROLL}%+)" if effect_stat_id else v["label"],
            "modStat": v["modStat"],
            "tradeUrl": url,
        })
        variant_links[v["id"]] = url
    item_variants["k4"] = full_k4_list

    shard_map = {"darkness_1": 0, "darkness_2": 1, "darkness_3": 2}
    slice_idx = shard_map.get(shard)
    my_vars = [
        v for i, v in enumerate(slot_variants)
        if slice_idx is None or (i % 3 == slice_idx)
    ]

    trade2_blocked = False
    variant_matched = 0
    for v in my_vars:
        if trade2_blocked:
            break
        filters = [{"id": v["stat_id"]}]
        if effect_stat_id:
            filters.append({"id": effect_stat_id, "value": {"min": DARKNESS_MIN_EFFECT_ROLL}})
        spec = {
            "name": base_spec.get("name"),
            "type": base_spec.get("type"),
            "identified": None,
            "corrupted": None,
            "ilvl_min": None,
            "stats_filters": filters,
        }
        fmt, tag, blocked, icon_url = fetch_trade2_item_price(
            active_league, spec, div_rate, div_per_currency, default_mode="darkness80"
        )
        if blocked:
            trade2_blocked = True
            print(f"WARNING: Trade2 API returned 403 on {shard}; stopping remaining queries")
            break
        if icon_url and "k4" not in icons:
            icons["k4"] = icon_url
        if fmt:
            variant_prices[v["id"]] = fmt
            variant_sources[v["id"]] = tag
            variant_matched += 1
            print(f"[darkness:{v['id']}] {v['label']}: {fmt['price']} {fmt['curr']} ({tag})")
        else:
            print(f"[darkness:{v['id']}] {v['label']}: no >=80% listing ({tag or 'empty'})")

    return {
        "shard": shard,
        "prices": prices,
        "priceSources": price_sources,
        "variantPrices": variant_prices,
        "variantPriceSources": variant_sources,
        "variantLinks": variant_links,
        "itemVariants": item_variants,
        "itemLinks": item_links,
        "icons": icons,
        "morior": {},
        "trade2_matched": 0,
        "trade2_unid_matched": 0,
        "trade2_total": 0,
        "variant_matched": variant_matched,
        "variant_total": len(my_vars),
    }


# ==============================================================================
# Morior Invictus 10-Mod Stat Resolver + Option B Sharded Price Checker
# ==============================================================================

def resolve_trade2_socket_filter() -> dict[str, str]:
    url = f"{TRADE2_BASE_URL}/api/trade2/data/filters"
    res, code, _ = fetch_json(url, is_trade2=True)
    if code == 200 and isinstance(res, dict) and isinstance(res.get("result"), list):
        best: tuple[int, str, str] | None = None
        for grp in res["result"]:
            if not isinstance(grp, dict) or not isinstance(grp.get("filters"), list):
                continue
            gid = str(grp.get("id") or "").strip()
            for flt in grp["filters"]:
                if not isinstance(flt, dict):
                    continue
                fid = str(flt.get("id") or "").strip()
                ftxt = str(flt.get("text") or "").lower().strip()
                score = 0
                if fid == "rune_sockets":
                    score = 100
                elif "rune" in fid and "socket" in fid:
                    score = 95
                elif "rune" in ftxt and "socket" in ftxt:
                    score = 90
                elif "augment" in ftxt and "socket" in ftxt:
                    score = 88
                elif fid == "sockets" and gid in ("equipment_filters", "socket_filters"):
                    score = 75
                if score > 0 and (best is None or score > best[0]):
                    best = (score, gid, fid)
        if best is not None:
            print(f"[morior:socket_filter] group={best[1]} id={best[2]}")
            return {"group": best[1], "id": best[2]}
    return dict(MORIOR_DEFAULT_SOCKET_FILTER)


def sample_morior_explicit_mods(league: str, item_name: str, item_type: str | None) -> list[str]:
    q_league = urllib.parse.quote(league, safe="")
    search_url = f"{TRADE2_BASE_URL}/api/trade2/search/poe2/{q_league}"
    probe_spec = {
        "name": item_name,
        "type": item_type,
        "identified": True,
        "corrupted": False,
        "stats_filters": [],
    }
    res, code, rl_wait = fetch_json(search_url, data=build_trade2_query(probe_spec, status_option="online"), is_trade2=True)
    time.sleep(max(TRADE2_DELAY_SEC, rl_wait))
    if code != 200 or not isinstance(res, dict) or not res.get("result"):
        return []
    qid = res.get("id")
    batch = [str(x) for x in res["result"][:10] if x]
    if not qid or not batch:
        return []
    furl = f"{TRADE2_BASE_URL}/api/trade2/fetch/{','.join(batch)}?query={urllib.parse.quote(str(qid), safe='')}&realm=poe2"
    fres, fcode, rl_wait2 = fetch_json(furl, is_trade2=True)
    time.sleep(max(TRADE2_DELAY_SEC, rl_wait2))
    if fcode != 200 or not isinstance(fres, dict):
        return []
    mods: list[str] = []
    for entry in fres.get("result") or []:
        item = entry.get("item") if isinstance(entry, dict) else None
        if not isinstance(item, dict):
            continue
        for m in item.get("explicitMods") or []:
            if isinstance(m, str) and m.strip() and m not in mods:
                mods.append(m.strip())
    return mods


def classify_morior_mod(text: str) -> str | None:
    tl = str(text or "").lower().strip()
    if not tl:
        return None
    if "spirit" in tl and not any(b in tl for b in ("reservation", "efficiency", "minion", "cost")):
        return "spirit"
    if "global defences" in tl or ("armour" in tl and "evasion" in tl and "energy shield" in tl):
        return "global_def"
    if "all elemental resistance" in tl or "all elemental resistances" in tl:
        return "all_res"
    if "all attributes" in tl or ("attributes" in tl and "requirement" not in tl and "damage" not in tl and "minion" not in tl):
        return "all_attr"
    if ("regenerate" in tl and "life" in tl) or "life regeneration" in tl:
        return "life_regen"
    if "maximum life" in tl and not any(b in tl for b in ("regen", "leech", "recoup", "flask", "minion", "cost")):
        return "life"
    if "maximum mana" in tl and not any(b in tl for b in ("regen", "leech", "recoup", "flask", "cost")):
        return "mana"
    if "chaos resistance" in tl and not any(b in tl for b in ("penetration", "damage", "maximum chaos")):
        return "chaos_res"
    if "stun threshold" in tl:
        return "stun"
    if ("critical" in tl and ("extra damage" in tl or "damage bonus" in tl) and ("reduced" in tl or "less" in tl)):
        return "crit_red"
    return None


def resolve_morior_stats(stats_payload: dict | list | None, sample_mods: list[str]) -> dict[str, dict]:
    if not isinstance(stats_payload, dict) or not isinstance(stats_payload.get("result"), list):
        return {}
    all_explicit: list[dict] = []
    for grp in stats_payload["result"]:
        if not isinstance(grp, dict) or not isinstance(grp.get("entries"), list):
            continue
        gid = str(grp.get("id") or "").lower()
        for e in grp["entries"]:
            if isinstance(e, dict) and (str(e.get("id") or "").startswith("explicit.") or gid == "explicit"):
                all_explicit.append(e)

    def to_tpl(s: str) -> str:
        return re.sub(r"\s+", " ", re.sub(r"[+-]?\d+(?:\.\d+)?", "#", str(s or "").strip().lower()))

    sample_tpls: set[str] = set()
    suffixes: list[str] = []
    for raw in sample_mods:
        ml = raw.strip().lower()
        m = re.search(r"((?:per|for each)\s+(?:filled\s+|socketed\s+)?(?:rune|soul core|augment|socket)[a-z\s]*)$", ml)
        if m:
            sample_tpls.add(to_tpl(raw))
            suf = m.group(1).strip()
            if suf not in suffixes:
                suffixes.append(suf)

    markers = (
        "per socketed", "for each socketed", "per rune or soul core",
        "per soul core or rune", "per socketed rune", "per socketed soul core",
        "per socketed augment", "per socket filled", "per filled socket",
    )
    all_keys = [m["key"] for m in MORIOR_ALL_MODS]
    cands: dict[str, list[tuple[int, str, str]]] = {k: [] for k in all_keys}
    for e in all_explicit:
        eid = str(e.get("id") or "")
        txt = str(e.get("text") or "").strip()
        if not eid or not txt or "|" in eid:
            continue
        tl = txt.lower()
        is_exact = to_tpl(txt) in sample_tpls
        has_suf = any(tl.endswith(s) or s in tl for s in suffixes)
        has_mk = any(mk in tl for mk in markers)
        if not (is_exact or has_suf or has_mk):
            continue
        if any(b in tl for b in ("gem", "skill", "abyss", "jewel", "red socket", "green socket", "blue socket", "white socket")):
            continue

        key = classify_morior_mod(txt)
        if not key or key not in cands:
            continue

        score = (200 if is_exact else 0) + (100 if has_suf else 0) + (50 if has_mk else 0)
        if any(w in tl for w in ("rune", "soul core", "augment")):
            score += 25
        if "#" in txt:
            score += 10
        if key == "global_def" and "global defences" in tl:
            score += 20
        if key == "life" and "%" in txt:
            score += 15
        if key == "mana" and "%" in txt:
            score += 15
        if key == "all_attr":
            if "all attributes" in tl:
                score += 20
            if "%" in txt:
                score += 15
        cands[key].append((score, eid, txt))

    out: dict[str, dict] = {}
    for k in all_keys:
        if cands[k]:
            cands[k].sort(key=lambda x: (-x[0], len(x[2])))
            _, bid, btxt = cands[k][0]
            out[k] = {"statId": bid, "modText": btxt}
            print(f"[morior:mod:{k}] {bid} -> {btxt!r}")
        else:
            out[k] = {"statId": "", "modText": ""}
            print(f"[morior:mod:{k}] MISSING")
    return out


def run_morior_shard(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    shard: str,
) -> dict:
    """Option B (Optimal 25 combos): sharded cleanly across morior_1, morior_2, morior_3."""
    empty_ret = {
        "shard": shard,
        "prices": {}, "priceSources": {},
        "variantPrices": {}, "variantPriceSources": {},
        "variantLinks": {}, "itemVariants": {},
        "itemLinks": {}, "icons": {}, "morior": {},
        "trade2_matched": 0, "trade2_unid_matched": 0, "trade2_total": 0,
        "variant_matched": 0, "variant_total": 0,
    }
    if not ENABLE_TRADE2:
        return empty_ret

    catalog = fetch_trade2_item_catalog()
    base = resolve_spec_with_catalog({"name": "Morior Invictus", "type": "Grand Regalia"}, catalog)
    item_name = base.get("name") or "Morior Invictus"
    item_type = base.get("type") or "Grand Regalia"
    socket_filter = resolve_trade2_socket_filter()

    stats_res, stats_code, _ = fetch_json(f"{TRADE2_BASE_URL}/api/trade2/data/stats", is_trade2=True)
    if stats_code != 200 or not stats_res:
        print(f"WARNING: Morior stats fetch failed on {shard} (code={stats_code})")
        return empty_ret

    sample_mods = sample_morior_explicit_mods(active_league, item_name, item_type)
    resolved_mods = resolve_morior_stats(stats_res, sample_mods)

    shard_map = {"morior_1": 0, "morior_2": 1, "morior_3": 2}
    slice_idx = shard_map.get(shard)
    my_combos = [
        c for i, c in enumerate(MORIOR_OPTIMAL_COMBOS)
        if slice_idx is None or (i % 3 == slice_idx)
    ]

    buckets = (
        ("u4", False, 4, 4),
        ("c4", True, 4, 4),
        ("c5", True, 5, None),
    )

    blocked_all = False
    floor_out: dict[str, dict] = {}
    matched_cells = 0
    total_cells = len(my_combos) * len(buckets)

    # Fetch base floor (4s uncorr & 4s corr with no stat filter) on morior_1 / full run
    if slice_idx in (None, 0):
        for bkey, is_corr, s_min, s_max in (("u4", False, 4, 4), ("c4", True, 4, 4)):
            f_url = build_trade2_web_url(
                active_league,
                name=item_name,
                item_type=item_type,
                identified=True,
                corrupted=is_corr,
                sockets_min=s_min,
                sockets_max=s_max,
                socket_filter=socket_filter,
            )
            fcell: dict = {"url": f_url}
            if not blocked_all:
                spec = {
                    "name": item_name,
                    "type": item_type,
                    "identified": True,
                    "corrupted": is_corr,
                    "sockets_min": s_min,
                    "sockets_max": s_max,
                    "socket_filter": socket_filter,
                    "stats_filters": [],
                }
                fmt, tag, blocked, _ = query_trade2_once(
                    active_league, spec, div_rate, div_per_currency,
                    mode=f"mor_floor_{bkey}", allow_online_fallback=True,
                )
                if blocked:
                    blocked_all = True
                elif fmt:
                    fcell["price"] = fmt["price"]
                    fcell["curr"] = fmt["curr"]
                    fcell["src"] = tag
                    print(f"[morior:floor:{bkey}] {fmt['price']} {fmt['curr']} ({tag})")
            floor_out[bkey] = fcell

    combos_out: list[dict] = []
    for cdef in my_combos:
        stat_ids = [resolved_mods.get(m, {}).get("statId", "") for m in cdef["mods"]]
        if not all(stat_ids):
            print(f"[morior:{cdef['id']}] skipped — unresolved stat IDs: {stat_ids}")
            continue
        stats_filters = [{"id": sid} for sid in stat_ids]
        row: dict = {"id": cdef["id"], "label": cdef["label"], "mods": list(cdef["mods"])}

        for bkey, is_corr, s_min, s_max in buckets:
            b_url = build_trade2_web_url(
                active_league,
                name=item_name,
                item_type=item_type,
                corrupted=is_corr,
                stats_filters=stats_filters,
                sockets_min=s_min,
                sockets_max=s_max,
                socket_filter=socket_filter,
            )
            cell: dict = {"url": b_url}
            if not blocked_all:
                spec = {
                    "name": item_name,
                    "type": item_type,
                    "identified": None,
                    "corrupted": is_corr,
                    "sockets_min": s_min,
                    "sockets_max": s_max,
                    "socket_filter": socket_filter,
                    "stats_filters": stats_filters,
                }
                fmt, tag, blocked, _ = query_trade2_once(
                    active_league, spec, div_rate, div_per_currency,
                    mode=f"mor_{bkey}", allow_online_fallback=True,
                )
                if blocked:
                    blocked_all = True
                    print(f"WARNING: Trade2 API returned 403 on {shard}; stopping remaining Morior queries")
                elif fmt:
                    cell["price"] = fmt["price"]
                    cell["curr"] = fmt["curr"]
                    cell["src"] = tag
                    matched_cells += 1
                    print(f"[morior:{cdef['id']}:{bkey}] {fmt['price']} {fmt['curr']} ({tag})")
                else:
                    print(f"[morior:{cdef['id']}:{bkey}] empty")
            row[bkey] = cell
        combos_out.append(row)

    return {
        "shard": shard,
        "prices": {},
        "priceSources": {},
        "variantPrices": {},
        "variantPriceSources": {},
        "variantLinks": {},
        "itemVariants": {},
        "itemLinks": {},
        "icons": {},
        "morior": {
            "league": active_league,
            "itemName": item_name,
            "itemType": item_type,
            "socketFilter": socket_filter,
            "mods": resolved_mods,
            "floor": floor_out,
            "combos": combos_out,
        },
        "trade2_matched": 0,
        "trade2_unid_matched": 0,
        "trade2_total": 0,
        "variant_matched": matched_cells,
        "variant_total": total_cells,
    }


def merge_morior_data(prev_morior: dict, partial_moriors: list[dict]) -> dict:
    """Merge Morior Invictus results cleanly across morior_1..3 shards with cached fallback."""
    merged: dict = {
        "league": prev_morior.get("league") if isinstance(prev_morior, dict) else "",
        "itemName": (prev_morior.get("itemName") if isinstance(prev_morior, dict) else None) or "Morior Invictus",
        "itemType": (prev_morior.get("itemType") if isinstance(prev_morior, dict) else None) or "Grand Regalia",
        "socketFilter": (
            dict(prev_morior["socketFilter"])
            if isinstance(prev_morior, dict) and isinstance(prev_morior.get("socketFilter"), dict)
            else dict(MORIOR_DEFAULT_SOCKET_FILTER)
        ),
        "mods": dict(prev_morior.get("mods") or {}) if isinstance(prev_morior, dict) else {},
        "floor": dict(prev_morior.get("floor") or {}) if isinstance(prev_morior, dict) else {},
    }

    valid_ids = {c["id"] for c in MORIOR_OPTIMAL_COMBOS}
    order_idx = {c["id"]: i for i, c in enumerate(MORIOR_OPTIMAL_COMBOS)}
    combos_by_id: dict[str, dict] = {}

    if isinstance(prev_morior, dict) and isinstance(prev_morior.get("combos"), list):
        for c in prev_morior["combos"]:
            if isinstance(c, dict) and c.get("id") in valid_ids:
                combos_by_id[c["id"]] = json.loads(json.dumps(c))

    def merge_cell(prev_cell: dict | None, new_cell: dict | None) -> dict:
        out = dict(prev_cell) if isinstance(prev_cell, dict) else {}
        if not isinstance(new_cell, dict):
            return out
        if isinstance(new_cell.get("url"), str) and new_cell["url"]:
            out["url"] = new_cell["url"]
        if "price" in new_cell and "curr" in new_cell:
            out["price"] = new_cell["price"]
            out["curr"] = new_cell["curr"]
            if "src" in new_cell:
                out["src"] = new_cell["src"]
        elif "price" in out and isinstance(out.get("src"), str) and not out["src"].startswith("cached:"):
            out["src"] = f"cached:{out['src']}"
        return out

    for pm in partial_moriors:
        if not isinstance(pm, dict):
            continue
        if pm.get("league"):
            merged["league"] = pm["league"]
        if pm.get("itemName"):
            merged["itemName"] = pm["itemName"]
        if pm.get("itemType"):
            merged["itemType"] = pm["itemType"]
        if isinstance(pm.get("socketFilter"), dict) and pm["socketFilter"].get("id"):
            merged["socketFilter"] = dict(pm["socketFilter"])
        if isinstance(pm.get("mods"), dict):
            for mk, mv in pm["mods"].items():
                if isinstance(mv, dict) and mv.get("statId"):
                    merged["mods"][mk] = mv
                elif mk not in merged["mods"]:
                    merged["mods"][mk] = mv
        if isinstance(pm.get("floor"), dict):
            for fk, fv in pm["floor"].items():
                if isinstance(fv, dict):
                    merged["floor"][fk] = merge_cell(merged["floor"].get(fk), fv)
        if isinstance(pm.get("combos"), list):
            for c in pm["combos"]:
                if not isinstance(c, dict) or c.get("id") not in valid_ids:
                    continue
                cid = c["id"]
                prev_row = combos_by_id.get(cid) or {}
                next_row = {
                    "id": cid,
                    "label": c.get("label") or prev_row.get("label") or cid,
                    "mods": c.get("mods") or prev_row.get("mods") or [],
                }
                for bkey in ("u4", "c4", "c5"):
                    next_row[bkey] = merge_cell(prev_row.get(bkey), c.get(bkey))
                combos_by_id[cid] = next_row

    merged["combos"] = [
        combos_by_id[cid]
        for cid in sorted(combos_by_id.keys(), key=lambda x: order_idx.get(x, 999))
    ]
    return merged


def run_trade2_subset(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    shard: str | None = None,
) -> dict:
    if shard in ("darkness_1", "darkness_2", "darkness_3"):
        return run_darkness_shard(active_league, div_rate, div_per_currency, shard)
    if shard in ("morior_1", "morior_2", "morior_3"):
        return run_morior_shard(active_league, div_rate, div_per_currency, shard)

    item_specs = {
        k: dict(v) for k, v in TRADE2_ITEM_TARGETS.items()
        if shard is None or v.get("shard") == shard
    }
    var_specs = {
        k: dict(v) for k, v in TRADE2_VARIANT_TARGETS.items()
        if shard is None or v.get("shard") == shard
    }

    prices: dict[str, dict] = {}
    price_sources: dict[str, str] = {}
    variant_prices: dict[str, dict] = {}
    variant_sources: dict[str, str] = {}
    variant_links: dict[str, str] = {}
    item_variants: dict[str, list[dict]] = {}
    item_links: dict[str, dict] = {}
    icons: dict[str, str] = {}

    if not ENABLE_TRADE2:
        return {
            "shard": shard or "all",
            "prices": prices, "priceSources": price_sources,
            "variantPrices": variant_prices, "variantPriceSources": variant_sources,
            "variantLinks": variant_links, "itemVariants": item_variants,
            "itemLinks": item_links, "icons": icons,
            "morior": {},
            "trade2_matched": 0, "trade2_unid_matched": 0,
            "trade2_total": len(item_specs),
            "variant_matched": 0, "variant_total": len(var_specs),
        }

    catalog = fetch_trade2_item_catalog()
    for k in list(item_specs.keys()):
        item_specs[k] = resolve_spec_with_catalog(item_specs[k], catalog)
    for k in list(var_specs.keys()):
        var_specs[k] = resolve_spec_with_catalog(var_specs[k], catalog)

    if any(spec.get("cm_ring") for spec in var_specs.values()):
        stats_url = f"{TRADE2_BASE_URL}/api/trade2/data/stats"
        stats_res, stats_code, _ = fetch_json(stats_url, is_trade2=True)
        if stats_code == 200 and stats_res:
            cm_map = resolve_cm_ring_stats(stats_res)
            if cm_map:
                print(f"[cm_rings] resolved from Trade2 stats API: {cm_map}")
                for vk, spec in var_specs.items():
                    ring_key = spec.get("cm_ring")
                    if ring_key and ring_key in cm_map:
                        spec["stats_filters"] = [{"id": cm_map[ring_key]}]
                        variant_links[vk] = build_trade2_web_url(
                            active_league,
                            name=spec.get("name"),
                            item_type=spec.get("type"),
                            stats_filters=[{"id": cm_map[ring_key]}],
                        )

    trade2_blocked = False
    trade2_matched = 0
    trade2_unid_matched = 0

    for item_key, spec in item_specs.items():
        item_links[item_key] = {
            "url": build_trade2_web_url(
                active_league,
                name=spec.get("name"),
                item_type=spec.get("type"),
                identified=spec.get("identified"),
                corrupted=spec.get("corrupted"),
                ilvl_min=spec.get("ilvl_min"),
            ),
            "label": "Trade",
        }
        if trade2_blocked:
            continue
        fmt, tag, blocked, icon_url = fetch_trade2_item_price(
            active_league, spec, div_rate, div_per_currency
        )
        if blocked:
            trade2_blocked = True
            print("WARNING: Trade2 API returned 403 (Cloudflare/WAF); skipping remaining Trade2 queries")
            continue
        if icon_url:
            icons[item_key] = icon_url
        if fmt:
            prices[item_key] = fmt
            price_sources[item_key] = tag
            trade2_matched += 1
            if tag.startswith("trade2:unid:"):
                trade2_unid_matched += 1
            print(f"[{item_key}] {fmt['price']} {fmt['curr']} ({tag})")
        else:
            print(f"[{item_key}] Trade2 lookup returned no price ({tag or 'empty'})")

    variant_matched = 0
    if not trade2_blocked:
        for var_key, spec in var_specs.items():
            if spec.get("name") and var_key not in variant_links:
                variant_links[var_key] = build_trade2_web_url(
                    active_league,
                    name=spec.get("name"),
                    item_type=spec.get("type"),
                    corrupted=spec.get("corrupted"),
                    stats_filters=spec.get("stats_filters"),
                )
            if trade2_blocked:
                break
            fmt, tag, blocked, _ = fetch_trade2_item_price(
                active_league, spec, div_rate, div_per_currency, default_mode="variant"
            )
            if blocked:
                trade2_blocked = True
                print("WARNING: Trade2 API returned 403 during variant lookups; skipping remaining variants")
                break
            if fmt:
                variant_prices[var_key] = fmt
                variant_sources[var_key] = tag
                variant_matched += 1
                print(f"[var:{var_key}] {fmt['price']} {fmt['curr']} ({tag})")
            else:
                print(f"[var:{var_key}] Trade2 lookup returned no price ({tag or 'empty'})")

    return {
        "shard": shard or "all",
        "prices": prices,
        "priceSources": price_sources,
        "variantPrices": variant_prices,
        "variantPriceSources": variant_sources,
        "variantLinks": variant_links,
        "itemVariants": item_variants,
        "itemLinks": item_links,
        "icons": icons,
        "morior": {},
        "trade2_matched": trade2_matched,
        "trade2_unid_matched": trade2_unid_matched,
        "trade2_total": len(item_specs),
        "variant_matched": variant_matched,
        "variant_total": len(var_specs),
    }


def merge_and_write(partials: list[dict], snap: dict, prev: dict, t0: float) -> None:
    active_league = snap["league"]
    league_slug = snap["league_slug"]
    div_rate = snap["div_rate"]
    div_per_currency = snap["div_per_currency"]
    exchange_entries = snap["exchange_entries"]
    stash_entries = snap["stash_entries"]
    discovered_cats = snap.get("discovered_cats") or []
    cat_verify_cache: dict[str, str] = {}
    url_verify_cache: dict[str, bool] = {}

    same_schema = prev.get("schemaVersion") == SCHEMA_VERSION
    prev_entries = prev.get("entries") if (same_schema and isinstance(prev.get("entries"), dict)) else {}
    prev_prices = prev.get("prices") if (same_schema and isinstance(prev.get("prices"), dict)) else {}
    prev_sources = prev.get("priceSources") if (same_schema and isinstance(prev.get("priceSources"), dict)) else {}
    prev_variant_prices = prev.get("variantPrices") if (same_schema and isinstance(prev.get("variantPrices"), dict)) else {}
    prev_variant_sources = prev.get("variantPriceSources") if (same_schema and isinstance(prev.get("variantPriceSources"), dict)) else {}
    prev_variant_links = prev.get("variantLinks") if (same_schema and isinstance(prev.get("variantLinks"), dict)) else {}
    prev_item_variants = prev.get("itemVariants") if (same_schema and isinstance(prev.get("itemVariants"), dict)) else {}
    prev_item_links = prev.get("itemLinks") if (same_schema and isinstance(prev.get("itemLinks"), dict)) else {}
    prev_icons = prev.get("icons") if (same_schema and isinstance(prev.get("icons"), dict)) else {}
    prev_tooltips = prev.get("tooltips") if isinstance(prev.get("tooltips"), dict) else {}
    prev_morior = prev.get("morior") if (same_schema and isinstance(prev.get("morior"), dict)) else {}

    catalog = fetch_trade2_item_catalog() if ENABLE_TRADE2 else {"uniques": {}, "non_uniques": {}}

    icons: dict[str, str] = dict(prev_icons)
    item_links: dict[str, dict] = dict(prev_item_links)
    entries: dict[str, dict[str, dict]] = {}
    matched_entries = 0
    total_entries = 0
    trade2_fallback_blocked = not ENABLE_TRADE2
    trade2_fallback_count = 0

    def try_trade2_fallback(item_id: str, display_name: str, is_unique: bool = False) -> tuple[dict | None, str, dict | None]:
        nonlocal trade2_fallback_blocked, trade2_fallback_count
        uniques = catalog.get("uniques") or {}
        non_uniques = catalog.get("non_uniques") or {}

        spec: dict | None = None
        if is_unique:
            hit = uniques.get(norm(display_name))
            spec = {
                "name": hit["name"] if hit else display_name,
                "identified": False,
                "corrupted": None,
                "ilvl_min": None,
                "fallback_clean": True,
            }
            if hit and hit.get("type"):
                spec["type"] = hit["type"]
        else:
            hit = non_uniques.get(norm(display_name))
            if hit and hit.get("type"):
                spec = {
                    "type": hit["type"],
                    "identified": None,
                    "corrupted": None,
                    "ilvl_min": None,
                }
            else:
                uhit = uniques.get(norm(display_name))
                if uhit:
                    spec = {
                        "name": uhit["name"],
                        "identified": None,
                        "corrupted": None,
                        "ilvl_min": None,
                    }
                    if uhit.get("type"):
                        spec["type"] = uhit["type"]
                else:
                    return None, "", None

        link_obj = {
            "url": build_trade2_web_url(
                active_league,
                name=spec.get("name"),
                item_type=spec.get("type"),
                identified=spec.get("identified"),
            ),
            "label": "Trade",
        }
        if trade2_fallback_blocked or trade2_fallback_count >= 12:
            return None, "", link_obj

        trade2_fallback_count += 1
        fmt, tag, blocked, icon_url = fetch_trade2_item_price(
            active_league, spec, div_rate, div_per_currency, default_mode="fallback"
        )
        if blocked:
            trade2_fallback_blocked = True
            return None, "trade2:blocked_403", link_obj
        if icon_url and item_id not in icons:
            icons[item_id] = icon_url
        return fmt, tag, link_obj

    # 1. Sync all Entry Fragments
    for boss_id, frag_map in ENTRY_TARGETS.items():
        entries[boss_id] = {}
        prev_boss_entries = prev_entries.get(boss_id) if isinstance(prev_entries.get(boss_id), dict) else {}
        for frag_id, aliases in frag_map.items():
            total_entries += 1
            fmt, tag, icon_url, link_obj = find_price(
                aliases,
                exchange_entries,
                stash_entries,
                div_rate,
                league_slug,
                item_kind="ninja_all",
                discovered_cats=discovered_cats,
                cat_verify_cache=cat_verify_cache,
                url_verify_cache=url_verify_cache,
            )
            if icon_url:
                icons[frag_id] = icon_url
            if link_obj:
                item_links[frag_id] = link_obj
            if fmt:
                entries[boss_id][frag_id] = fmt
                matched_entries += 1
                print(f"[entry:{boss_id}:{frag_id}] {fmt['price']} {fmt['curr']} ({tag}) url={link_obj['url'] if link_obj else ''}")
            else:
                disp = ENTRY_DISPLAY_NAMES.get(frag_id, aliases[0])
                log_near_misses(frag_id, disp, exchange_entries, stash_entries)
                fb_fmt, fb_tag, fb_link = try_trade2_fallback(frag_id, disp, is_unique=False)
                if fb_link:
                    item_links[frag_id] = fb_link
                if fb_fmt:
                    entries[boss_id][frag_id] = fb_fmt
                    matched_entries += 1
                    print(f"[entry:{boss_id}:{frag_id}] {fb_fmt['price']} {fb_fmt['curr']} ({fb_tag})")
                elif isinstance(prev_boss_entries.get(frag_id), dict) and "price" in prev_boss_entries[frag_id]:
                    entries[boss_id][frag_id] = prev_boss_entries[frag_id]

    tang_entry = entries.get("tangmazu", {}).get("ef_tang_1")
    entry_cost = tang_entry["price"] if tang_entry else prev.get("entryCost", 3.3)
    entry_curr = tang_entry["curr"] if tang_entry else prev.get("entryCurr", "div")

    prices: dict[str, dict] = {}
    price_sources: dict[str, str] = {}
    variant_prices: dict[str, dict] = {}
    variant_sources: dict[str, str] = {}
    variant_links: dict[str, str] = {
        k: v for k, v in prev_variant_links.items() if is_valid_variant_key(k) and isinstance(v, str)
    }
    item_variants: dict[str, list[dict]] = {
        k: v for k, v in prev_item_variants.items() if isinstance(v, list)
    }
    partial_moriors: list[dict] = []

    trade2_matched = 0
    trade2_unid_matched = 0
    variant_matched = 0

    for part in partials:
        if not isinstance(part, dict):
            continue
        for k, v in (part.get("prices") or {}).items():
            if k in ITEM_TARGETS and isinstance(v, dict) and "price" in v and "curr" in v:
                prices[k] = v
        for k, v in (part.get("priceSources") or {}).items():
            if k in ITEM_TARGETS and isinstance(v, str):
                price_sources[k] = v
        for k, v in (part.get("variantPrices") or {}).items():
            if is_valid_variant_key(k) and isinstance(v, dict) and "price" in v and "curr" in v:
                variant_prices[k] = v
        for k, v in (part.get("variantPriceSources") or {}).items():
            if is_valid_variant_key(k) and isinstance(v, str):
                variant_sources[k] = v
        for k, v in (part.get("variantLinks") or {}).items():
            if is_valid_variant_key(k) and isinstance(v, str):
                variant_links[k] = v
        for k, arr in (part.get("itemVariants") or {}).items():
            if isinstance(arr, list) and arr:
                existing_list = item_variants.get(k, [])
                by_id = {x["id"]: x for x in existing_list if isinstance(x, dict) and x.get("id")}
                for x in arr:
                    if isinstance(x, dict) and x.get("id"):
                        by_id[x["id"]] = x
                item_variants[k] = sorted(by_id.values(), key=lambda x: x["id"])
        for k, v in (part.get("itemLinks") or {}).items():
            if (k in ITEM_TARGETS or k in ENTRY_DISPLAY_NAMES) and isinstance(v, dict) and isinstance(v.get("url"), str):
                item_links[k] = v
        for k, v in (part.get("icons") or {}).items():
            if isinstance(v, str) and v:
                icons[k] = v
        pm = part.get("morior")
        if isinstance(pm, dict) and (pm.get("combos") or pm.get("mods") or pm.get("floor")):
            partial_moriors.append(pm)
        trade2_matched += int(part.get("trade2_matched") or 0)
        trade2_unid_matched += int(part.get("trade2_unid_matched") or 0)
        variant_matched += int(part.get("variant_matched") or 0)

    morior_data = merge_morior_data(prev_morior, partial_moriors)

    active_de_ids = {
        v["id"] for v in item_variants.get("k4", [])
        if isinstance(v, dict) and isinstance(v.get("id"), str)
    }

    def is_active_variant_key(vk: str) -> bool:
        if vk in TRADE2_VARIANT_TARGETS:
            return True
        if str(vk).startswith("de_"):
            return vk in active_de_ids
        return False

    for vk, vv in prev_variant_prices.items():
        if is_active_variant_key(vk) and vk not in variant_prices and isinstance(vv, dict) and "price" in vv and "curr" in vv:
            variant_prices[vk] = vv
            if vk in prev_variant_sources:
                variant_sources[vk] = f"cached:{prev_variant_sources[vk]}"

    variant_prices = {k: v for k, v in variant_prices.items() if is_active_variant_key(k)}
    variant_sources = {k: v for k, v in variant_sources.items() if is_active_variant_key(k)}
    variant_links = {k: v for k, v in variant_links.items() if is_active_variant_key(k)}

    for uid, uspec in UNIQUE_ITEMS.items():
        resolved_u = resolve_spec_with_catalog({"name": uspec["name"]}, catalog)
        item_links[uid] = {
            "url": build_trade2_web_url(
                active_league,
                name=resolved_u.get("name"),
                item_type=resolved_u.get("type"),
                identified=False,
                ilvl_min=uspec.get("ilvl_min"),
            ),
            "label": "Trade",
        }

    # 2. Match remaining items strictly on poe.ninja
    for item_key, aliases in ITEM_TARGETS.items():
        is_u = item_key in UNIQUE_ITEMS
        is_ninja_strict = item_key in NINJA_STRICT_IDS
        kind = "unique" if is_u else "ninja_all"
        fmt, tag, icon_url, link_obj = find_price(
            aliases,
            exchange_entries,
            stash_entries,
            div_rate,
            league_slug,
            item_kind=kind,
            discovered_cats=discovered_cats,
            cat_verify_cache=cat_verify_cache,
            url_verify_cache=url_verify_cache,
            allow_any_stash_if_strict_miss=is_ninja_strict,
        )
        if icon_url and item_key not in icons:
            icons[item_key] = icon_url
        if item_key in NINJA_URL_OVERRIDES:
            item_links[item_key] = {
                "url": f"https://poe.ninja/poe2/economy/{league_slug}/{NINJA_URL_OVERRIDES[item_key]}",
                "label": "Ninja",
            }
        elif not is_u and link_obj:
            item_links[item_key] = link_obj

        if item_key in prices:
            continue

        spec = TRADE2_ITEM_TARGETS.get(item_key)
        if spec and spec.get("identified") is False and not spec.get("fallback_clean"):
            prev_row = prev_prices.get(item_key)
            prev_src = str(prev_sources.get(item_key) or "")
            if (
                isinstance(prev_row, dict)
                and "price" in prev_row
                and "curr" in prev_row
                and ("trade2:unid" in prev_src)
            ):
                prices[item_key] = prev_row
                price_sources[item_key] = f"cached:{prev_src}"
                print(f"[{item_key}] keeping cached Unid price {prev_row['price']} {prev_row['curr']} ({prev_src})")
                continue

        if fmt:
            prices[item_key] = fmt
            price_sources[item_key] = tag
            u_dbg = f" url={link_obj['url']}" if link_obj else ""
            print(f"[{item_key}] {fmt['price']} {fmt['curr']} ({tag}){u_dbg}")
            continue

        if not is_u:
            disp_name = WIKI_TOOLTIP_TITLES.get(item_key, aliases[0])
            log_near_misses(item_key, disp_name, exchange_entries, stash_entries)
            if is_ninja_strict:
                print(f"[{item_key}] STRICT poe.ninja item missing — NOT falling back to Trade2")
                continue

            fb_fmt, fb_tag, fb_link = try_trade2_fallback(item_key, disp_name, is_unique=False)
            if fb_link and item_key not in NINJA_URL_OVERRIDES:
                item_links[item_key] = fb_link
            if fb_fmt:
                prices[item_key] = fb_fmt
                price_sources[item_key] = fb_tag
                print(f"[{item_key}] {fb_fmt['price']} {fb_fmt['curr']} ({fb_tag})")
                continue

    for k, v in prev_prices.items():
        if k in ITEM_TARGETS and k not in prices and isinstance(v, dict) and "price" in v and "curr" in v:
            prices[k] = v
            if k in prev_sources:
                price_sources[k] = f"cached:{prev_sources[k]}"

    tooltips = fetch_wiki_tooltips(prev_tooltips, icons)

    payload = {
        "schemaVersion": SCHEMA_VERSION,
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "league": active_league,
        "divRate": div_rate,
        "entryCost": entry_cost,
        "entryCurr": entry_curr,
        "entries": entries,
        "prices": prices,
        "priceSources": price_sources,
        "variantPrices": variant_prices,
        "variantPriceSources": variant_sources,
        "variantLinks": variant_links,
        "itemVariants": item_variants,
        "itemLinks": item_links,
        "icons": icons,
        "tooltips": tooltips,
        "morior": morior_data,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    elapsed = time.monotonic() - t0
    k4_cnt = len(item_variants.get("k4", []))
    mor_cnt = len(morior_data.get("combos", []))
    print(
        f"DONE in {elapsed:.1f}s schema=v{SCHEMA_VERSION} league={payload['league']} divRate={div_rate} "
        f"entries={matched_entries}/{total_entries} "
        f"trade2={trade2_matched}/{len(TRADE2_ITEM_TARGETS)} "
        f"(unid={trade2_unid_matched}/{len(TRADE2_ITEM_TARGETS)}) "
        f"variants={variant_matched}/{len(TRADE2_VARIANT_TARGETS)+k4_cnt} k4_slots={k4_cnt} "
        f"morior_combos={mor_cnt}/{len(MORIOR_OPTIMAL_COMBOS)} "
        f"links={len(item_links)} icons={len(icons)} tooltips={len(tooltips)}/{len(WIKI_TOOLTIP_TITLES)} "
        f"matched_items={len(prices)}/{len(ITEM_TARGETS)}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync PoE 2 boss prices (single or matrix shard/merge).")
    parser.add_argument("--shard", choices=SHARD_NAMES, help="Run only one Trade2 shard and write partial JSON.")
    parser.add_argument("--out", type=Path, help="Output path for --shard partial JSON.")
    parser.add_argument("--merge", nargs="+", type=Path, help="Merge shard JSON files + poe.ninja into data/prices.json.")
    args = parser.parse_args()

    t0 = time.monotonic()
    prev = load_existing()
    prev_div = pick_number(prev, ("divRate",))

    if args.shard:
        snap = fetch_poe_ninja_snapshot(prev_div, currency_only=True)
        part = run_trade2_subset(
            snap["league"], snap["div_rate"], snap["div_per_currency"], shard=args.shard
        )
        out_file = args.out or Path(f"partials/{args.shard}.json")
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(json.dumps(part, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        elapsed = time.monotonic() - t0
        print(
            f"SHARD {args.shard} DONE in {elapsed:.1f}s "
            f"trade2={part['trade2_matched']}/{part['trade2_total']} "
            f"variants={part['variant_matched']}/{part['variant_total']} -> {out_file}"
        )
        return

    if args.merge:
        partials: list[dict] = []
        for p in args.merge:
            if p.is_dir():
                for fp in sorted(p.glob("*.json")):
                    partials.append(json.loads(fp.read_text(encoding="utf-8")))
            elif p.exists():
                partials.append(json.loads(p.read_text(encoding="utf-8")))
        snap = fetch_poe_ninja_snapshot(prev_div, currency_only=False)
        merge_and_write(partials, snap, prev, t0)
        return

    snap = fetch_poe_ninja_snapshot(prev_div, currency_only=False)
    part_main = run_trade2_subset(snap["league"], snap["div_rate"], snap["div_per_currency"], shard=None)
    part_dark = run_darkness_shard(snap["league"], snap["div_rate"], snap["div_per_currency"], shard="darkness_all")
    part_mor = run_morior_shard(snap["league"], snap["div_rate"], snap["div_per_currency"], shard="morior_all")
    merge_and_write([part_main, part_dark, part_mor], snap, prev, t0)


if __name__ == "__main__":
    main()
