# Public release readiness

The repository is currently private. This checklist is a proposed release gate, not authorization to publish.

## Technical and methodological
- [ ] Review the repository reorganization and confirm preserved content and compatibility.
- [ ] Confirm the existing design and catalog match the intended edition and no unsupported claims are presented as verified.
- [ ] Run the example and repository tests; record environment, failures and limitations.
- [ ] Distinguish documentation, demonstration, candidate contracts, implemented behavior and empirical validation.
- [ ] Review README, release status, attribution, contribution and reporting guidance.

## Rights, security and governance
- [ ] Inspect the full upstream Git history, branches, tags, releases, assets and workflows for secrets, private data and material that cannot be published. Inspect commit author metadata if it may contain private information.
- [ ] Confirm contributor rights and third-party licenses; approve license configuration and add full license texts.
- [ ] Review name/trademark availability and legal implications of disclosure if patent rights matter.
- [ ] Determine and test a private vulnerability reporting route and moderation process.
- [ ] Approve governance charter and appoint decision/review roles as appropriate; distinguish the proposed Foundation from the current project.
- [ ] Confirm the intended repository owner, name, visibility and release scope.

## Publication decision
- [ ] Maintainer explicitly approves the review diff or private pull request.
- [ ] Maintainer separately approves license adoption and the visibility change.
- [ ] Inspect final public tree and links after publication and issue a clearly labeled pre-release announcement.

If any blocking issue remains, keep the repository private. Do not change visibility or publish materials merely because the repository structure is prepared.
