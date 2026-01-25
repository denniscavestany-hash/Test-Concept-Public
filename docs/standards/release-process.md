# Release Process

## Purpose
Guidelines for releasing new versions.

## Release Steps
1. **Prepare**: Update version numbers and changelog
2. **Test**: Run full test suite
3. **Build**: Create release build
4. **Tag**: Tag release in git (`v1.0.0`)
5. **Deploy**: Deploy to production
6. **Announce**: Communicate release to stakeholders

## Versioning
Follow Semantic Versioning (SemVer):
- **Major**: Breaking changes (1.0.0)
- **Minor**: New features (0.1.0)
- **Patch**: Bug fixes (0.0.1)

## Changelog
- Document all changes
- Group by type (Features, Fixes, Breaking)
- Include migration guide for breaking changes

## Best Practices
- Automate release process
- Tag all releases
- Maintain detailed release notes
- Test releases in staging first
