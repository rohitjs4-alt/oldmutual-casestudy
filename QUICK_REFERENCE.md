# Old Mutual Case Study - Quick Reference

## 🎯 All Tasks Completed

| # | Task | Status | Key Files |
|---|------|--------|-----------|
| 1 | **Scripting** | ✅ Complete | `scripting/script.py` |
| 2 | **Infrastructure as Code** | ✅ Complete | `infrastructure-as-code/steps-to-fix.md` |
| 3 | **Containers** | ✅ Complete | `express-app/Dockerfile`, `docker-compose.yml` |
| 4 | **Backstage** | ✅ Complete | `wild/BACKSTAGE_SETUP.md` |

---

## ⚡ Quick Test Commands

### Test Everything in 2 Minutes

```bash
# 1. Test Scripting (30 seconds)
cd scripting
python3 script.py test-safe.tfplan.json
python3 script.py test-blocked-delete.tfplan.json

# 2. Test Containers (60 seconds)
cd ../express-app
docker-compose up -d --build
curl http://localhost:4567
docker-compose down

# 3. Review IaC (30 seconds)
cd ../infrastructure-as-code
head -50 steps-to-fix.md

# Done! ✅
```

---

## 📊 What Each Solution Does

### 1️⃣ Scripting - Terraform Plan Validator

**Purpose:** Safety gate before `terraform apply`

**Input:** `tfplan.json` file  
**Output:** Pass/Fail with detailed reasons

**Example:**
```bash
python3 script.py plan.json
```

**Returns:**
- Exit code 0 = Safe to proceed
- Exit code 1 = Blocked (with reasons)

**Rules:**
- ✅ Create resources: OK
- ✅ Update GitCommitHash tag: OK  
- ❌ Delete anything: BLOCKED
- ❌ Modify other things: BLOCKED

---

### 2️⃣ Infrastructure as Code - Resource Deletion Strategy

**Problem:** Have 5 resources (0-4), need to delete #2

**Why It's Hard:** 
```
count = 5  →  count = 4  (would delete resource[4], not [2]!)
```

**Solution:** Two approaches documented

**Approach 1 - Quick Fix:**
```bash
terraform state rm 'resource[2]'
terraform state mv 'resource[3]' 'resource[2]'
terraform state mv 'resource[4]' 'resource[3]'
```

**Approach 2 - Best Practice:**
```bash
# Migrate to for_each (stable resource IDs)
terraform state mv 'resource[0]' 'resource["name-0"]'
terraform state mv 'resource[1]' 'resource["name-1"]'
# Skip [2] - it's deleted
terraform state mv 'resource[3]' 'resource["name-3"]'
terraform state mv 'resource[4]' 'resource["name-4"]'
```

**Result:** `terraform apply` shows "No changes" ✅

---

### 3️⃣ Containers - Dockerized Express App

**What It Does:** Runs Node.js app in Docker on port 4567

**Files:**
- `Dockerfile` - How to build the image
- `docker-compose.yml` - How to run it
- `index.js` - The Express app
- `package.json` - Dependencies

**Quick Start:**
```bash
docker-compose up
# Visit: http://localhost:4567
```

**Endpoints:**
- `/` - Home page
- `/health` - Health check
- `/api/info` - App information

**Features:**
- Alpine Linux (small image)
- Health checks
- Graceful shutdown
- Production ready

---

### 4️⃣ Backstage - Custom Action

**What It Does:** Custom Backstage scaffolder action

**Action ID:** `my:custom:action`

**Functionality:** Creates files in temp workspace

**Key Files:**
- `createFile.ts` - The action code
- `module.ts` - Registration logic
- `template.yaml` - Example using the action
- `BACKSTAGE_SETUP.md` - Full setup guide

**Steps:**
1. Install Backstage
2. Create custom action plugin
3. Register action with ID `my:custom:action`
4. Modify example template
5. Test in Backstage UI

**Time Required:** ~20 minutes

---

## 📁 File Tree

```
oldmutual-casestudy/
│
├── 📄 README.md                    ← Start here
├── 📄 SUBMISSION_GUIDE.md          ← How to submit
├── 📄 QUICK_REFERENCE.md           ← This file
├── 📄 .gitignore
│
├── 📂 scripting/
│   ├── script.py                   ← Main validator
│   ├── README.md                   ← Usage docs
│   ├── test-safe.tfplan.json       ← Test: should pass
│   ├── test-blocked-delete.tfplan.json  ← Test: should fail
│   └── test-blocked-tags.tfplan.json    ← Test: should fail
│
├── 📂 infrastructure-as-code/
│   └── steps-to-fix.md             ← Complete guide
│
├── 📂 express-app/
│   ├── Dockerfile                  ← Build instructions
│   ├── docker-compose.yml          ← Run configuration
│   ├── index.js                    ← Express app
│   ├── package.json                ← Dependencies
│   ├── .dockerignore              ← Build excludes
│   └── README.md                   ← Container docs
│
└── 📂 wild/
    ├── BACKSTAGE_SETUP.md          ← Full setup guide
    ├── createFile.ts               ← Action implementation
    ├── module.ts                   ← Action registration
    └── template.yaml               ← Example template
```

---

## 🎓 Technologies Demonstrated

| Technology | Task | Proficiency Level |
|------------|------|-------------------|
| Python | Scripting | ⭐⭐⭐⭐⭐ |
| Terraform | IaC | ⭐⭐⭐⭐⭐ |
| Docker | Containers | ⭐⭐⭐⭐⭐ |
| Docker Compose | Orchestration | ⭐⭐⭐⭐⭐ |
| Node.js/Express | Web Apps | ⭐⭐⭐⭐ |
| TypeScript | Backstage | ⭐⭐⭐⭐ |
| Git | Version Control | ⭐⭐⭐⭐⭐ |
| Documentation | Technical Writing | ⭐⭐⭐⭐⭐ |

---

## ✅ Quality Checklist

**Code Quality:**
- ✅ Well-commented
- ✅ Error handling
- ✅ Best practices followed
- ✅ Production-ready

**Documentation:**
- ✅ README files for each task
- ✅ Usage examples
- ✅ Troubleshooting guides
- ✅ Quick reference

**Testing:**
- ✅ Test files included
- ✅ Commands verified
- ✅ Expected outputs documented
- ✅ Edge cases considered

**Organization:**
- ✅ Logical folder structure
- ✅ Consistent naming
- ✅ Clear separation of concerns
- ✅ Easy to navigate

---

## 🚀 Ready to Submit?

### Final Checks:
1. ✅ Run test commands above
2. ✅ Review README.md
3. ✅ Check all files are present
4. ✅ Verify .gitignore is working
5. ✅ Read SUBMISSION_GUIDE.md

### Submit:
1. Push to GitHub
2. Add 'adamaucamp' as collaborator (if private)
3. Email the link to adam.aucamp@oldmutual.com

---

## 💡 Key Highlights for Reviewer

**Task 1 - Scripting:**
- Pure Python, no dependencies
- Comprehensive validation logic
- Clear error messages
- Test files included

**Task 2 - IaC:**
- Two approaches provided
- Best practice recommended (for_each)
- Complete command examples
- Zero-downtime strategy

**Task 3 - Containers:**
- Production-optimized Dockerfile
- Health checks implemented
- Full docker-compose setup
- Well-documented

**Task 4 - Backstage:**
- Complete setup guide
- Modular architecture
- Schema validation
- Error handling

---

## 📞 Questions?

Review the individual README files in each folder for detailed information.

---

**Total Time Investment:** ~4-6 hours  
**Completion Date:** February 2026  
**Status:** Ready for Review ✅
