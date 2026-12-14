# 06 · Hand-off formats

Every staff agent returns its work in one of these shapes so the Chief of Staff
can merge and test it without re-reading prose.

## Research packet (Research → Auditor → Chief)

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
`r1`, `r2` are local keys; the Chief of Staff maps them to real `refs.id` and
`sources.id` (reusing an existing source when it is the same work).

## Audit report (Auditor → Chief)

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

## Edit report (Editor → Chief)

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
