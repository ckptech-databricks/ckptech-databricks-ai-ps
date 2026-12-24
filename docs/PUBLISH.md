# Publishing to GitHub
Target: https://github.com/ckp-databricks/databricks-ai-ps.git. Connector reported public repository, default branch main, size 0, pull=true, push=false. No remote changes were made. Verify remote state and obtain write access first. Do not force push. From the extracted repository folder, for a still-empty remote:

```bash
git init -b main
git add .
git commit -m "Add AI-augmented Databricks architecture and pre-sales playbook"
git remote add origin https://github.com/ckp-databricks/databricks-ai-ps.git
git push -u origin main
```

If remote has commits, clone it to another folder, copy these files while reviewing collisions, create a branch, commit and open a PR. Do not overwrite existing files or history. Authenticate using your approved GitHub credentials locally, never paste tokens into chat. This is a public repository: review all files for sensitive material before pushing.
