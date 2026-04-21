# Docker Data Validation Pipeline

A practical demonstration of how to validate datasets inside a Docker build pipeline, ensuring bad data never reaches production.

## Project Structure

\`\`\`
docker-validation-project/
├── data/
│   └── dataset.csv       
├── validate.py           
├── Dockerfile            
└── README.md             
\`\`\`

## How It Works

Data validation is baked directly into the Docker build process. If the dataset fails any validation check, the build stops immediately and no image is created.

### Validation Checks
- ✅ Required columns exist (id, label, feature_1)
- ✅ No empty or null values
- ✅ No duplicate IDs

## The Key Concept

The validation script uses sys.exit(1) to signal failure. Docker treats any non-zero exit code from a RUN command as a build failure, stopping the pipeline immediately.

In the Dockerfile:
- RUN python validate.py -- If this fails, build stops here

## Usage

### Run with valid data
docker build -t validation-demo .

Expected output:
Starting validation...
✅ Column check passed
✅ Null check passed
✅ ID uniqueness check passed
🎉 All validations passed! Safe to proceed.

### Simulate bad data
Edit data/dataset.csv to introduce bad data:
id,label,feature_1
1,cat,0.5
2,dog,0.8
1,cat,
4,dog,0.9

Rebuild:
docker build -t validation-demo .

Expected output:
Starting validation...
✅ Column check passed
❌ Empty value in row 3, column 'feature_1'
ERROR: failed to build

## Why This Matters

- Fail fast: catch bad data at build time, not in production
- Shift left: move data quality checks as early as possible
- Automated: no manual data checking required
- Self-healing: fix the data, rebuild, pipeline recovers

## Layer Caching Benefit

Docker caches each build layer. If data and scripts are unchanged, subsequent builds complete in seconds reusing cached layers.

## Tech Stack
- Docker
- Python 3.11
- Python built-in csv module (no external dependencies)

## Author
Aderonke - DevOps Engineer
