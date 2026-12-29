# Contributing to Noesis

Thank you for your interest in open inquiry infrastructure. This project is in pre-release research and design. Contribution intake and licensing are pending approval; do not assume an open license for new software until the maintainers adopt one. The existing CTPBOK source is CC BY 4.0.

Once contributions open:

1. Search the documentation and existing decisions. Describe the issue or uncertainty, intended improvement, relevant scope, alternatives and proposed verification.
2. For source corrections, supply edition, component/operation ID, printed page, affected field and the proposed correction. Preserve original source semantics and attribute adaptations.
3. For changes to architecture or methodology, include an ADR or traceability update. Explain whether the change concerns source requirements, design decisions or implementation choices.
4. For code, use a focused change with positive and negative tests, identify simulated mechanisms, and maintain dependency boundaries. Do not put real credentials, confidential data, or unrestricted external execution in fixtures.
5. For research, provide a versioned reproducible protocol, input rights and limitations. Report negative and inconclusive results.
6. Send a pull request for maintainer review. Review quality, security, provenance, scope, proportionality, dependencies, and license compatibility. Include what would reopen the decision.

Local checks (Python 3.12 candidate baseline):

```sh
python3 examples/meap_example.py --test
python3 -m unittest discover -s tests -v
```

The tests establish limited software/artifact properties, not general analytical adequacy. Discuss disagreements respectfully and challenge claims without attacking persons. No real-world harassment, discrimination, exposure of private data, or retaliation is acceptable. Report security concerns privately as outlined in [SECURITY.md](SECURITY.md).

See [GOVERNANCE.md](GOVERNANCE.md) and [licensing recommendation](governance/licensing.md).
