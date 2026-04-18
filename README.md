# Hermes + Paperclip GitHub Testing Repository

## Purpose

This repository is used to test the Hermes agent + Paperclip orchestration workflow for GitHub operations including:
- Clone repositories
- read_file/write_file files
- Commit changes
- Push branches
- Create Pull Requests

## Repository Structure

```
hermes-render-github-testing/
├── README.md                    # This file
├── TEST-README.md               # Test file for write operations
├── test-script.py               # Simple test script
├── test-document.md             # Test document
└── .github/
    └── workflows/
        └── test.yml            # Test GitHub Actions workflow
```

## Test Operations

### 1. Clone Test
```bash
git clone https://github.com/Construct-AI-primary/hermes-render-github-testing.git
```

### 2. Write Test
```bash
echo "# Updated $(date)" >> TEST-README.md
git add TEST-README.md
git commit -m "Test commit from Hermes"
git push origin main
```

### 3. PR Test
```bash
git checkout -b feature/hermes-test
echo "# New Feature" > FEATURE.md
git add FEATURE.md
git commit -m "Add feature from Hermes"
git push origin feature/hermes-test
gh pr create --title "Hermes Test PR" --body "Testing PR creation"
```

## Verification

Check PR status:
```bash
gh pr list --state open
```

## Notes

- This repo is for testing only
- Created: 2026-04-18
- Owner: Construct-AI
