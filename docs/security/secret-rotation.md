# Secret Rotation Guide

## ⚠️ URGENT: Exposed Credentials Detected

During the security audit on 2025-09-23, the following credentials were found exposed in the local `.env` file:

### Compromised Tokens (ROTATE IMMEDIATELY)

1. **GitHub Personal Access Token**
   - Token prefix: `ghp_fTGKl...`
   - Rotation steps:
     1. Go to https://github.com/settings/tokens
     2. Revoke the compromised token immediately
     3. Generate a new token with minimal required scopes
     4. Update local `.env` with the new token
     5. Never commit `.env` files to version control

2. **HuggingFace API Token**
   - Token prefix: `hf_VqowW...`
   - Rotation steps:
     1. Go to https://huggingface.co/settings/tokens
     2. Revoke the compromised token
     3. Create a new read-only token (unless write access is required)
     4. Update local `.env` with the new token
     5. Use environment-specific tokens for dev/staging/prod

## Security Best Practices

### Environment Variables
- ✅ `.env` files are properly excluded in `.gitignore`
- ✅ `.env.example` exists with safe placeholders
- ⚠️ Never commit real credentials to version control
- ⚠️ Use different credentials for each environment

### Token Management
1. **Principle of Least Privilege**: Only grant minimal required permissions
2. **Regular Rotation**: Rotate credentials every 90 days
3. **Monitoring**: Enable audit logs for all API tokens
4. **Secure Storage**: Use a secrets manager in production (e.g., AWS Secrets Manager, HashiCorp Vault)

### Git History Cleanup (if needed)
If secrets were ever committed to git history, use BFG Repo-Cleaner:
```bash
# Download BFG
wget https://repo1.maven.org/maven2/com/madgag/bfg/1.14.0/bfg-1.14.0.jar

# Remove all .env files from history
java -jar bfg-1.14.0.jar --delete-files .env

# Force push cleaned history (coordinate with team)
git reflog expire --expire=now --all && git gc --prune=now --aggressive
git push --force
```

### Preventive Measures
1. **Pre-commit hooks**: Added to scan for secrets before commits
2. **CI/CD scanning**: GitHub Actions workflow includes secret scanning
3. **Regular audits**: Monthly security scans using trufflehog/gitleaks

## Compliance Checklist
- [ ] Rotate all exposed credentials
- [ ] Verify new credentials work
- [ ] Update `.env` locally (never commit)
- [ ] Review access logs for any unauthorized usage
- [ ] Enable 2FA on all service accounts
- [ ] Document incident in security log

## Contact
For security concerns, contact: security@your-organization.com