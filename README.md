# AI Column Namer: Cryptic Columns To Snake_Case Names

A command line sketch that samples ten rows of a CSV, asks a model for descriptive snake_case column names, resolves duplicate suggestions with suffixes, and writes a renamed CSV.

Write-up with honest limits: https://muhammadrauf.com/ai-column-namer-rename-dataframe-columns/

## Honest scope

- The skeleton is real: seeded sampling, JSON mapping requested at low temperature, suggestions cleaned to lowercase snake_case shape, duplicates suffixed in order, output defaults to a new renamed_ file.
- The collision fix has a hole, verified directly: proposing user_name, user_name and user_name_1 returns user_name, user_name_1, user_name_1. Duplicate final headers are written silently. Duplicate input headers crash the sampler, verified.
- Ten rows of raw values are sent to a third party model with no redaction, masking, warning or cell length cap. A one hundred thousand character cell is sent whole, verified. No types, null rates, ranges or distinct counts are sent, and an all missing column is named from its cryptic header alone, verified.
- Cleanup removes characters instead of converting them, verified: 123 Amount becomes 123amount, a café identifier becomes caf_id, a b and a-b both become ab. No reserved word, length or cross run consistency checks. A non string suggestion crashes the resolver, verified.
- Partial mappings apply silently, verified: unnamed columns keep cryptic headers under a success message. No preview, approval step or saved mapping file.
- Missing key or model failure silently renames with a clean_ prefix, run unlabelled, still celebrates success.
- CSV only with default encoding, no dry run, output can overwrite the input export, hardcoded model, no timeout, retry or cost ceiling. Test import path breaks relative imports.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Column-Namer.git
cd AI-Column-Namer
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.namer_ai legacy_export.csv renamed_export.csv
```

## Usage

Use it on a copy of a small, non sensitive export. Read every proposed header against the data before anything downstream consumes the renamed file, and keep your own old to new mapping record.

## Testing

Syntax checks passed on all five Python files on 28 December 2026. The sampler and collision resolver were executed directly with pandas against suffix collisions in both orders, naming edge cases, non string suggestions, empty and all missing columns, duplicate input headers, partial mappings and a one hundred thousand character sample value. The existing pytest suite was not run because pytest, the model library and dotenv are not installed in this check, and its import path was verified against the code. No live model was called.

## Build order

1. Track emitted names, suffix until truly unique, assert it.
2. Print old beside new, require approval, save the mapping.
3. Validate mapping covers every column, fail on partial.
4. Label fallback mode, fail loudly with no key.
5. Redact or pattern-mask samples, cap cell length.
6. Send types, null rates and distinct counts as context.
7. Trim underscores, handle leading digits and reserved words.
8. Refuse output overwriting input, create parent folders.
9. Fix test imports, cover suffix collision and partial maps.
10. Add dry run, timeout, retry and a cost ceiling.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
