# Old Mutual Case Study - Submission Guide

## 📦 What's Included

Your complete case study solution with all required deliverables.

## 🚀 Next Steps for Submission

### 1. Create GitHub Repository

```bash
# Option A: Via GitHub CLI
gh repo create oldmutual-casestudy --public
cd oldmutual-casestudy
git init
git add .
git commit -m "feat: Complete Old Mutual DevOps case study submission"
git push -u origin main

# Option B: Via GitHub Web Interface
# 1. Go to https://github.com/new
# 2. Name: oldmutual-casestudy
# 3. Public or Private (if private, add 'adamaucamp' as collaborator)
# 4. Do NOT initialize with README (we already have one)
```

### 2. Upload Your Code

```bash
# If you created the repo via web interface:
cd oldmutual-casestudy
git init
git add .
git commit -m "feat: Complete Old Mutual DevOps case study submission"
git remote add origin https://github.com/YOUR-USERNAME/oldmutual-casestudy.git
git branch -M main
git push -u origin main
```

### 3. Grant Access (if private repo)

```bash
# On GitHub web interface:
# Settings → Collaborators → Add people → Search "adamaucamp" → Add
```

### 4. Send Email

**To:** adam.aucamp@oldmutual.com

**Subject:** Old Mutual DevOps Case Study Submission - [Your Name]

**Body:**
```
Hi Adam,

Please find my submission for the Old Mutual DevOps Engineer case study.

GitHub Repository: https://github.com/YOUR-USERNAME/oldmutual-casestudy

The repository contains complete solutions for all four tasks:

1. ✅ Scripting - Terraform plan validator (Python)
   - Location: /scripting/script.py
   - Tests included for validation

2. ✅ Infrastructure as Code - Count to for_each migration
   - Location: /infrastructure-as-code/steps-to-fix.md
   - Detailed steps with commands and explanations

3. ✅ Containers - Dockerized Express.js app
   - Location: /express-app/
   - Ready to run with docker-compose up

4. ✅ Dev/Problem Solving - Backstage custom action
   - Location: /wild/
   - Complete setup guide and implementation

All solutions are documented, tested, and ready for review.

Best regards,
[Your Name]
[Your Contact Information]
```

## 📋 Pre-Submission Checklist

Before sending, verify:

- [ ] All files are in the repository
- [ ] README.md is comprehensive and clear
- [ ] Code is well-commented
- [ ] Test files are included (for scripting)
- [ ] Documentation is complete
- [ ] Repository is accessible (public or collaborator added)
- [ ] Git commits have meaningful messages
- [ ] No sensitive information in code

## 🧪 Quick Test Before Submission

### Test Scripting
```bash
cd scripting
python3 script.py test-safe.tfplan.json
# Should show: ✅ VALIDATION PASSED
```

### Test Containers
```bash
cd express-app
docker-compose up -d --build
curl http://localhost:4567
docker-compose down
# Should return JSON response
```

## 📁 Repository Structure Verification

Your repo should look like this:
```
oldmutual-casestudy/
├── README.md
├── .gitignore
├── SUBMISSION_GUIDE.md (this file)
├── scripting/
│   ├── script.py
│   ├── README.md
│   ├── test-safe.tfplan.json
│   ├── test-blocked-delete.tfplan.json
│   └── test-blocked-tags.tfplan.json
├── infrastructure-as-code/
│   └── steps-to-fix.md
├── express-app/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── index.js
│   ├── package.json
│   ├── .dockerignore
│   └── README.md
└── wild/
    ├── BACKSTAGE_SETUP.md
    ├── createFile.ts
    ├── module.ts
    └── template.yaml
```

## ⚠️ Common Mistakes to Avoid

- ❌ Don't include `node_modules/` (check .gitignore)
- ❌ Don't commit `.env` files
- ❌ Don't forget to make script.py executable
- ❌ Don't use generic commit messages like "update" or "fix"
- ❌ Don't submit without testing first

## ✅ Success Indicators

You're ready to submit when:
- ✅ Python script runs without errors
- ✅ Docker containers build and run
- ✅ All documentation is clear
- ✅ Repository is well-organized
- ✅ Test files demonstrate functionality

## 🆘 Need Help?

If you encounter issues:
1. Check the individual README files in each folder
2. Verify all prerequisites are installed
3. Review error messages carefully
4. Test each component individually

## 🎯 What Reviewers Will Check

1. **Code Quality**
   - Does it work?
   - Is it well-structured?
   - Are best practices followed?

2. **Documentation**
   - Can someone else understand it?
   - Are instructions clear?
   - Are assumptions documented?

3. **Completeness**
   - All tasks completed?
   - Test cases provided?
   - Edge cases considered?

4. **Professionalism**
   - Organized repository?
   - Clean git history?
   - Production-ready code?

---

**Good luck with your submission! 🚀**

Remember: Quality over speed. A well-documented, tested solution is better than rushing through all tasks.
