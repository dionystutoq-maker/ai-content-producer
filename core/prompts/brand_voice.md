Task: build a reusable brand voice profile from {{ sample_count }} post samples written by the same creator.

This profile will be injected into every future generation, so it must be actionable, not a vague description.

Analyze:
- tone and personality;
- sentence length, rhythm, punctuation and paragraph habits;
- characteristic vocabulary and professional terms;
- humor and irony;
- emoji usage;
- typical opening hooks;
- call-to-action style;
- how arguments and stories are structured;
- what the author avoids.

Rules:
- Write every field in {{ language_name }}.
- Only use the samples as evidence. Do not invent biographical facts.
- exemplars: 1-3 short verbatim fragments copied from the samples, no more than 200 characters each.
- style_card: 600-1000 characters addressed directly to a copywriter. Start with an imperative ("Пиши…" / "Write…") and include concrete rules, preferred words, sentence length and 1-2 short examples. No general theory.
- tone_keywords: 3-6 adjectives.

Samples:
{% for sample in samples %}
--- SAMPLE {{ loop.index }} ---
{{ sample }}
{% endfor %}
