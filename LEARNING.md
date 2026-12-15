# Five characters, six bytes and a rejected edition

A curator receives a report that a file has the correct SHA-256 digest but fails the edition check. Before changing the digest, ask which quantity the catalogue editor counted.

The [validation record](VALIDATION.md) distinguishes three external references, one fictional local note in a separate example and a check of the edition's files. Its altered copies also exposed an unexpected extra file and an unexpected nested manifest. The [manifest tests](tests/test_manifest.py) let us isolate a different failure without changing a distributed file.

## Count the same payload twice

Consider the text `café` followed by one line feed. Here the final letter is the single Unicode character U+00E9. Count the characters and then inspect the UTF-8 encoding.

```python
text = "caf\u00e9\n"
payload = text.encode("utf-8")
print(len(text), len(payload), payload.hex(" "))
```

The output is `5 6 63 61 66 c3 a9 0a`. The first three letters each take one byte, the accented letter takes two, and the line feed takes one. A declaration of five bytes is wrong even if the digest was calculated from the correct six bytes. The [edition verifier](scripts/verify_manifest.py) checks the size before comparing the digest.

## Diagnose the failure

Assume each change below starts from the same valid six-byte file and its correct manifest entry. Predict the first failure before reading the answers.

1. The recorded size changes to 5. The file and digest stay unchanged.
2. The curator replaces the initial lower-case c with an upper-case C and preserves the old manifest.
3. An extra copy of the manifest appears in a subfolder.
4. The declared size changes from the integer 6 to the JSON number 6.0.

## Answer key

| Case | First failure | What to investigate |
| --- | --- | --- |
| 1 | Size mismatch | Check whether an editor counted characters instead of encoded bytes. |
| 2 | Checksum mismatch | Compare the changed bytes with the approved revision. The size is still six. |
| 3 | Inventory mismatch | The root manifest excludes itself. An undeclared nested file is still extra. |
| 4 | Invalid declared size | The verifier requires a non-negative integer. A float fails the type check even when numerically equal. |

Run these checks in a clean checkout from the repository root. The tests create disposable inventories.

```sh
python3 -m unittest discover -s tests -p 'test_manifest.py' -v
python3 scripts/verify_manifest.py
```

Preserve the failed comparison and identify the intended revision before issuing a new manifest. A successful rerun establishes consistency with that manifest. A separate review must establish whether the source is trustworthy, the argument holds and redistribution is permitted. The [curation guide](docs/METHODS.md) explains which records support each judgement.
