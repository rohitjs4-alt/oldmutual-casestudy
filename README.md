# Old Mutual DevOps Engineer Case Study

Complete solutions for the Old Mutual technical assessment.

## 📋 Table of Contents
- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Task Solutions](#task-solutions)
  - [1. Scripting](#1-scripting)
  - [2. Infrastructure as Code](#2-infrastructure-as-code)
  - [3. Containers](#3-containers)
  - [4. Dev/Problem Solving](#4-devproblem-solving)
- [Quick Start Guide](#quick-start-guide)
- [Testing Instructions](#testing-instructions)

---

## Overview

This repository contains solutions for all four technical tasks:

1. **Scripting** - Terraform plan validator (Python)
2. **Infrastructure as Code** - Count to for_each migration strategy
3. **Containers** - Dockerized Express.js application
4. **Dev/Problem Solving** - Backstage custom action

---

## Repository Structure

```
oldmutual-casestudy/
├── README.md                          # This file
│
├── scripting/
│   ├── script.py                      # Terraform plan validator
│   └── README.md                      # Usage documentation
│
├── infrastructure-as-code/
│   └── steps-to-fix.md               # Detailed migration steps
│
├── express-app/
│   ├── Dockerfile                     # Container definition
│   ├── docker-compose.yml            # Compose configuration
│   ├── index.js                      # Express application
│   ├── package.json                  # Dependencies
│   ├── .dockerignore                 # Docker ignore rules
│   └── README.md                     # Container documentation
│
└── wild/
    ├── BACKSTAGE_SETUP.md            # Complete setup guide
    ├── createFile.ts                 # Custom action implementation
    ├── module.ts                     # Action registration
    └── template.yaml                 # Example template
```

---

## Task Solutions

### 1. Scripting

**Objective:** Validate Terraform plans against security policies.

**Solution:** Python script that validates `tfplan.json` files.

**Rules Enforced:**
- ✅ Allow: Resource creation
- ✅ Allow: Tag updates (GitCommitHash only)
- ❌ Block: Resource deletion
- ❌ Block: Any other modifications

**Location:** `/scripting/script.py`

**Usage:**
```bash
cd scripting
python3 script.py <tfplan.json>
```

**Documentation:** [scripting/README.md](scripting/README.md)

---

### 2. Infrastructure as Code

**Objective:** Delete the 2nd resource from a count-based configuration without affecting others.

**Challenge:** 
- Original: 5 resources using `count`
- Requirement: Remove resource[2]
- Constraint: `terraform apply` must show "no changes"

**Solution:** Two approaches provided:
1. Quick fix using `terraform state mv`
2. Recommended: Migration to `for_each`

**Location:** `/infrastructure-as-code/steps-to-fix.md`

**Key Commands:**
```bash
# Remove target resource
terraform state rm 'resource[2]'

# Migrate to for_each addressing
terraform state mv 'resource[0]' 'resource["name-0"]'
```

**Documentation:** [infrastructure-as-code/steps-to-fix.md](infrastructure-as-code/steps-to-fix.md)

---

### 3. Containers

**Objective:** Dockerize Express.js app on port 4567.

**Solution:** 
- Optimized Dockerfile using Alpine Linux
- Docker Compose with health checks
- Production-ready configuration

**Location:** `/express-app/`

**Quick Start:**
```bash
cd express-app
docker-compose up --build
```

**Access:** http://localhost:4567

**Features:**
- Health check endpoint
- Graceful shutdown
- Multi-stage potential
- Production optimized

**Documentation:** [express-app/README.md](express-app/README.md)

---

### 4. Dev/Problem Solving

**Objective:** Create Backstage custom action with ID `my:custom:action`.

**Solution:**
- Backstage scaffolder module
- Custom action creates files in temp workspace
- Modified example template

**Location:** `/wild/`

**Action ID:** `my:custom:action`

**Functionality:** Creates a new file in the temporary workspace

**Files:**
- `createFile.ts` - Action implementation
- `module.ts` - Backend registration
- `template.yaml` - Example template using the action
- `BACKSTAGE_SETUP.md` - Complete setup guide

**Documentation:** [wild/BACKSTAGE_SETUP.md](wild/BACKSTAGE_SETUP.md)

---

## Quick Start Guide

### Prerequisites
- Python 3.6+
- Docker & Docker Compose
- Node.js 18+ (for Backstage)
- Terraform (for IaC testing)

### 1. Test Scripting Solution
```bash
cd scripting
python3 script.py test1.tfplan.json
```

### 2. Review IaC Solution
```bash
cd infrastructure-as-code
cat steps-to-fix.md
```

### 3. Run Containerized App
```bash
cd express-app
docker-compose up --build
curl http://localhost:4567
```

### 4. Setup Backstage (Time: 15-20 mins)
```bash
cd wild
cat BACKSTAGE_SETUP.md
# Follow the detailed instructions
```

---

## Testing Instructions

### Scripting
```bash
# Test with various plan files
cd scripting
for file in *.tfplan.json; do
    echo "Testing: $file"
    python3 script.py "$file"
    echo "---"
done
```

Expected exit codes:
- `0` - Plan is safe to apply
- `1` - Plan blocked or error

### Containers
```bash
# Build and test
cd express-app
docker-compose up -d --build

# Health check
curl http://localhost:4567/health

# Test endpoints
curl http://localhost:4567/
curl http://localhost:4567/api/info

# Cleanup
docker-compose down
```

### Infrastructure as Code
Review the markdown document for step-by-step validation commands.

### Backstage
Follow the setup guide in `wild/BACKSTAGE_SETUP.md` for complete testing procedure.

---

## Technical Details

### Technologies Used
- **Python 3** - Scripting (no external dependencies)
- **Terraform** - Infrastructure as Code
- **Docker** - Containerization
- **Docker Compose** - Container orchestration
- **Node.js/Express** - Web application
- **Backstage** - Developer portal platform
- **TypeScript** - Backstage plugin development

### Design Decisions

**Scripting:**
- Pure Python (standard library only) for portability
- Comprehensive error messages for debugging
- Exit codes for CI/CD integration

**Containers:**
- Alpine Linux for minimal image size
- Health checks for reliability
- Environment variable configuration
- Production-ready practices

**Infrastructure:**
- Recommended `for_each` over `count` for stability
- State manipulation using official commands
- Zero downtime migration strategy

**Backstage:**
- Modular plugin architecture
- Schema validation for inputs
- Comprehensive logging
- Error handling

---

## Development Notes

### Code Quality
- ✅ Well-commented code
- ✅ Error handling implemented
- ✅ Documentation provided
- ✅ Production-ready practices

### Best Practices
- ✅ Security considerations
- ✅ Scalability in mind
- ✅ Maintainability focused
- ✅ Following official guidelines

---

## Submission Checklist

- ✅ Task 1: Scripting complete
- ✅ Task 2: IaC documentation complete
- ✅ Task 3: Containerization complete
- ✅ Task 4: Backstage setup guide complete
- ✅ All code tested and functional
- ✅ Documentation comprehensive
- ✅ Repository well-organized
- ✅ Ready for review

---

## Contact

For questions or clarifications about this submission, please contact via the provided email.

---

## License

This case study solution is submitted as part of the Old Mutual recruitment process.

---

**Last Updated:** February 2026  
**Candidate:** [Your Name]  
**Position:** DevOps Engineer
