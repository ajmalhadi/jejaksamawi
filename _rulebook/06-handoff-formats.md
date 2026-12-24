# 06 · Hand-off formats

Every staff agent returns its work in one of these shapes so the Brain
can merge and test it without re-reading prose.

## Research packet (Research → Auditor → Brain)

```json
{
  "slice": "Short description of the slice, e.g. Abbasid caliphs al-Mahdi to al-Amin",
  "attach_to": ["existing_node_id"],
  "nodes": [
    {
      "id": "harun_rasyid",
      "n": "Harun al-Rasyid",
      "ar": "هارون الرشيد",
      "alt": "Khalifah Abbasiyah kelima",
      "src": "h",
      "parent": "mahdi_abbasi",
      "mum": null,
      "side": null,
      "yr": "763–809 M; khalifah 786–809 M",
      "yrsrc": "al-Tabari, Tarikh, jil. 8",
      "era": null,
      "bangsa": "Arab (Quraisy, Bani Hasyim)",
      "bahasa": "Arab",
      "dis": null,
      "notes": [
        { "text": "Fact for the card.", "ref": "r1" }
      ],
      "map": {
        "level": "site | group | country | none",
        "pins": [
          { "place": "Baghdad", "label": "Baghdad", "country": "Iraq",
            "iso": "368", "lat": 33.3406, "lon": 44.4009 }
        ],
        "geonote": "Why this map level was chosen",
        "ref": "r2"
      },
      "refs": ["r1", "r2"]
    }
  ],
  "relations": [
    { "type": "spouse", "from_id": "harun_rasyid", "to_id": "zubaidah",
      "note": null, "ref": "r1" },
    { "type": "succeed", "from_id": "hadi_abbasi", "to_id": "harun_rasyid",
      "note": null, "ref": "r1" }
  ],
  "refs": {
    "r1": { "source": "al-Tabari, Tarikh al-Rusul wa al-Muluk",
            "edition": "SUNY trans., vol. 30", "locator": "pp. 90–95",
            "category": "klasik_islam" },
    "r2": { "source": "Pleiades", "edition": null,
            "locator": "place 893951 (Baghdad)", "category": "lokasi_arkeologi" }
  },
  "exclusions": [
    { "item": "Name or fact", "reason": "Why it could not be verified" }
  ],
  "questions_for_ajmal": []
}
```

The example values only show the shape; each real value needs its own check.
`r1`, `r2` are local keys; the Brain maps them to real `refs.id` and
`sources.id` (reusing an existing source when it is the same work).

## Audit report (Auditor → Brain)

```json
{
  "summary": { "pass": 0, "fix": 0, "reject": 0 },
  "items": [
    { "target": "node:harun_rasyid.yr", "verdict": "fix",
      "reason": "Source gives 766 for birth, not 763",
      "change": "763 → 766", "checked_at": "source + locator actually opened" }
  ]
}
```

List only items that are `fix` or `reject` in `items`; everything not listed is
`pass`.

## Edit report (Editor → Brain)

```json
{
  "edits": [
    { "id": "harun_rasyid", "field": "notes[0]",
      "before": "old text", "after": "new text" }
  ],
  "flags": [
    { "id": "harun_rasyid", "issue": "Rewording would change meaning; left as is" }
  ]
}
```

## Language packet (Evolusi Bahasa)

Same idea as the research packet, using the columns of `languages`
(`id`, `parent_id`, `family`, `name`, `short_name`, `native`, `grp`, `y0`, `y1`,
`year_sourced`, `year_label`, `dead`, `liturgical`, `disputed`, `stage`,
`place`, `script`, `speakers`, `status`, `notes`, `geo`, `geonote`) and
`lang_contacts` (`from_id`, `to_id`, `types`, `note`), with refs and exclusions
as above.

## Topic brief (Trend & Topik Researcher → Brain)

```json
{
  "window": "2027-01-04 to 2027-01-10",
  "topics": [
    { "topic": "Short topic name", "why_now": "season, question from comments, search interest",
      "evidence": "where the signal came from (aggregate, no personal names)",
      "data_ready": "yes | partly | no — is the matching data already in Supabase?",
      "suggested_format": "video | carousel | both" }
  ]
}
```

At most 5 topics. `data_ready: no` means Research must complete the data before
Media can use the topic.

## Script packet (Idea & Skrip → Research Auditor / Editor → Ajmal)

```json
{
  "content_id": "JS021",
  "series": "Generasi Nabi",
  "format": "video | carousel",
  "hook": "First line (the option Ajmal picked; empty until then)",
  "hook_options": [
    { "text": "At most 12 words", "type": "fakta-ganjil | nombor-kontras | tengah-babak | salah-faham | petikan | soalan | bayangkan",
      "facts": ["f1"] }
  ],
  "lines": [
    { "n": 1, "text": "Script line or slide copy", "facts": ["f1"] }
  ],
  "facts": {
    "f1": { "claim": "Exact claim in the line", "from": "supabase | new",
            "node_id": "existing_id or null",
            "source": "Work", "locator": "surah:ayah / volume:page / hadith no." }
  },
  "caption": "Caption text",
  "hashtags": ["#JejakSamawi"],
  "ustaz_review": true,
  "exclusions": [ { "item": "Fact", "reason": "Why it was cut" } ]
}
```

Only facts with `"from": "new"` go to the Research Auditor, who returns an audit
report in the usual format with targets like `fact:f1`.

## Weekly impact report (Impact → Brain)

```json
{
  "window": "7 days to 2027-01-10, read 2027-01-11",
  "headline": {
    "site_visitors": { "value": 0, "change": "+0%" },
    "video_views":   { "value": 0, "change": "+0%" },
    "follows":       { "value": 0, "change": "+0%" }
  },
  "best":    { "content_id": "JS0xx", "reason": "One line" },
  "weakest": { "content_id": "JS0xx", "reason": "One line" },
  "site_pages_from_social": ["/tokoh/<id>/"],
  "recommendations": [
    { "type": "topic | format | time", "change": "What to do", "expected": "What it should improve" }
  ],
  "hooks": {
    "videos": [ { "content_id": "JS0xx", "hook": "Text", "type": "bayangkan", "platform": "tiktok",
                  "views_48h": 0, "vs_median": "+0%", "engagement_rate": "0%", "avg_watch_s": null } ],
    "types":  [ { "type": "bayangkan", "platform": "tiktok", "n": 0,
                  "verdict": "Berkesan | Setara | Kurang berkesan | Isyarat awal" } ],
    "suggestions": [ { "content_id": "JS0xx", "current": "Text", "suggested": "Text", "why": "Number behind it" } ]
  },
  "watch": ["Signal with too little data so far"],
  "missing": ["Numbers that were not available"]
}
```
