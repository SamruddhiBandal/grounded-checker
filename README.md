# Grounded or not

A Python 3 command-line checker for comparing an answer with a policy.
It uses the standard library and runs locally.

```sh
python checker.py policy.txt answer.txt
python -m unittest -v
```

Each answer statement gets a verdict and, when supported, the matching
reference statement. Matching ignores case, whitespace, and trailing sentence
punctuation. It preserves numbers and negation. Missing evidence is reported
as `not_supported`.

This deliberately conservative baseline misses paraphrases and evidence spread
across sentences. It can also split abbreviations incorrectly and treat
multiple claims joined by a conjunction as one statement. With more time,
I'd improve sentence and clause segmentation first, then evaluate paraphrase
matching against annotated examples with changed numbers and negation.

The fixtures in `test_checker.py` were generated with Codex for development.
SafeAI asks for personally written examples. Add your own supported,
unsupported, and mixed cases before submitting.

The files under examples/ are Codex-generated examples selected by the applicant. To run one:

    python checker.py examples/mixed/policy.txt examples/mixed/answer.txt
