# Gotchas

Surprising behaviour of outside systems, found while running this skill.

| ID | Gotcha | Status | Guarded by | Found in |
|---|---|---|---|---|
| G-01 | Ollama thinking models (seen with `gemma4:12b`, Ollama 0.32.1) spend the whole `num_predict` budget on hidden reasoning and return an empty `response` (done_reason `length`, `thinking` field also empty). `"think": false` fixes it. | Guarded | `skills/joke-web/scripts/blind_web.py` sends `"think": false` on every call | First full web run, 2026-12-05: only layer 1 printed |
| G-02 | The Ollama desktop app's server loaded `gemma4:12b` with a 131k-token context (apparently the app's own context setting: a plain `ollama serve` on the same PC defaulted to 4k); generation ran at ~0.2 s per token against ~0.025 s at `num_ctx` 4096. | Guarded | `skills/joke-web/scripts/blind_web.py` sends `num_ctx` 4096 | Speed checks, 2026-12-05 |
